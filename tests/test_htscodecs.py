# Copyright (c) 2026, Leiden University Medical Center
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice,
#    this list of conditions and the following disclaimer.
#
# 2. Redistributions in binary form must reproduce the above copyright notice,
#    this list of conditions and the following disclaimer in the documentation
#    and/or other materials provided with the distribution.
#
# 3. Neither the name of the copyright holder nor the names of its
#    contributors may be used to endorse or promote products derived from
#    this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
# ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE
# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
# CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
# SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
# INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
# CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
# ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.

from pathlib import Path

from htscodecs import (
    arith_uncompress
)

import pytest

TEST_DATA = Path(__file__).parent / "dat"
TEST_NAMES = Path(__file__).parent / "names"


def _arith_compressed_data_pairs():
    result_files = [path
                    for path in TEST_DATA.iterdir()
                    if path.is_file()
                    ]
    compressed_dir = TEST_DATA / "arith"
    compressed_files = list(compressed_dir.iterdir())
    for result_file in result_files:
        basename = result_file.name
        for compressed_file in compressed_files:
            if compressed_file.stem == basename:
                yield (compressed_file, result_file)


@pytest.mark.parametrize(["compressed_file", "result_file"],
                         list(_arith_compressed_data_pairs()))
def test_arith_uncompress(compressed_file: Path, result_file: Path):
    compressed = compressed_file.read_bytes()
    result = result_file.read_bytes()
    assert arith_uncompress(compressed) == result
