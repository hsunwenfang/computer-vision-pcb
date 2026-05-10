#include <pybind11/pybind11.h>
#include <pybind11/numpy.h>
#include <opencv2/core.hpp>
#include <opencv2/imgproc.hpp>

namespace py = pybind11;

// Convert numpy array to cv::Mat (borrows data, no copy)
cv::Mat numpy_to_mat(py::array_t<uint8_t> arr) {
    auto buf = arr.request();
    int rows = buf.shape[0];
    int cols = buf.shape[1];
    return cv::Mat(rows, cols, CV_8UC1, buf.ptr);
}

// Convert cv::Mat to numpy array (copies data)
py::array_t<uint8_t> mat_to_numpy(const cv::Mat& mat) {
    return py::array_t<uint8_t>(
        {mat.rows, mat.cols},
        {(int)mat.step[0], (int)mat.step[1]},
        mat.data
    );
}

// Non-rectangular mean filter using a binary mask
// mask: 2D uint8 numpy array (nonzero = include pixel)
py::array_t<uint8_t> mean_filter(py::array_t<uint8_t> input, py::array_t<uint8_t> mask) {
    auto img = numpy_to_mat(input);
    auto mbuf = mask.request();
    int mrows = mbuf.shape[0];
    int mcols = mbuf.shape[1];
    uint8_t* mptr = (uint8_t*)mbuf.ptr;

    int pad_y = mrows / 2;
    int pad_x = mcols / 2;

    cv::Mat padded;
    cv::copyMakeBorder(img, padded, pad_y, pad_y, pad_x, pad_x, cv::BORDER_REFLECT);

    cv::Mat out = cv::Mat::zeros(img.rows, img.cols, CV_8UC1);

    // Count nonzero mask entries
    int count = 0;
    for (int i = 0; i < mrows * mcols; i++) {
        if (mptr[i]) count++;
    }
    if (count == 0) count = 1;

    for (int r = 0; r < img.rows; r++) {
        for (int c = 0; c < img.cols; c++) {
            int sum = 0;
            for (int mr = 0; mr < mrows; mr++) {
                for (int mc = 0; mc < mcols; mc++) {
                    if (mptr[mr * mcols + mc]) {
                        sum += padded.at<uint8_t>(r + mr, c + mc);
                    }
                }
            }
            out.at<uint8_t>(r, c) = (uint8_t)(sum / count);
        }
    }

    return mat_to_numpy(out);
}

PYBIND11_MODULE(custom_filter, m) {
    m.def("mean_filter", &mean_filter,
          "Non-rectangular mean filter. Args: image (HxW uint8), mask (MxN uint8)");
}
