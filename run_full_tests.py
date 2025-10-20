#!/usr/bin/env python
import os
import sys
import subprocess
import tempfile
import shutil


class InTempDir(object):

    def __init__(self, suffix='', prefix='tmp', delete=True):
        """TODO: Implement this function"""
        pass

    def __enter__(self):
        """TODO: Implement this function"""
        pass

    def __exit__(self, *exc_info):
        """TODO: Implement this function"""
        pass

def test1():
    with InTempDir(prefix='scuba-systest'):
        with open('.scuba.yml', 'w+t') as f:
            f.write('image: debian:8.2\n')

        in_data = 'success'

        with open('file.in', 'w+t') as f:
            f.write(in_data)

        subprocess.check_call(['scuba', '/bin/sh', '-c', 'cat file.in >> file.out'])

        with open('file.out', 'rt') as f:
            out_data = f.read()

        assert in_data == out_data

def main():
    test1()
    print('All is good.')

if __name__ == '__main__':
    main()
