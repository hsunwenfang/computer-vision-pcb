from setuptools import setup, Extension
import pybind11
import subprocess

def get_opencv_flags(flag):
    return subprocess.check_output(['pkg-config', '--' + flag, 'opencv4']).decode().split()

ext = Extension(
    'custom_filter',
    sources=['custom_filter.cpp'],
    include_dirs=[pybind11.get_include()],
    extra_compile_args=['-std=c++17'] + get_opencv_flags('cflags'),
    extra_link_args=get_opencv_flags('libs'),
)

setup(
    name='custom_filter',
    ext_modules=[ext],
)
