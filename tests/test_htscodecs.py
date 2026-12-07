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
    arith_compress,
    arith_uncompress,
    rans_compress_4x16,
    rans_compress_4x8,
    rans_uncompress_4x16,
    rans_uncompress_4x8,
    tok3_decode_names,
    tok3_encode_names,
)

import pytest

TEST_DATA = Path(__file__).parent / "dat"
TEST_NAMES = Path(__file__).parent / "names"


TEST_DATA_FILES = [path for path in TEST_DATA.iterdir()
                   if path.is_file()]
TEST_NAME_FILES = [path for path in TEST_NAMES.iterdir()
                   if path.is_file()]


@pytest.mark.parametrize("test_data_file", TEST_DATA_FILES)
@pytest.mark.parametrize("stripe", range(16))
@pytest.mark.parametrize("cat", (True, False))
@pytest.mark.parametrize("rle", (True, False))
@pytest.mark.parametrize("pack", (True, False))
@pytest.mark.parametrize("no_size", (True, False))
def test_arith(
        test_data_file: Path,
        stripe: int,
        no_size: bool,
        cat: bool,
        rle: bool,
        pack: bool
):
    data = test_data_file.read_bytes()
    compressed = arith_compress(data,
                                stripe=stripe,
                                no_size=no_size,
                                cat=cat,
                                rle=rle,
                                pack=pack,
                                )
    assert arith_uncompress(compressed) == data


@pytest.mark.parametrize("test_data_file", TEST_DATA_FILES)
@pytest.mark.parametrize("stripe", range(16))
@pytest.mark.parametrize("cat", (True, False))
@pytest.mark.parametrize("rle", (True, False))
@pytest.mark.parametrize("pack", (True, False))
@pytest.mark.parametrize("no_size", (True, False))
@pytest.mark.parametrize("x32", (True, False))
@pytest.mark.parametrize("order", (0, 1))
def test_rans4x16(
        test_data_file: Path,
        order: int,
        stripe: int,
        no_size: bool,
        cat: bool,
        rle: bool,
        pack: bool,
        x32: bool,
):
    data = test_data_file.read_bytes()
    compressed = rans_compress_4x16(data,
                                    order=order,
                                    stripe=stripe,
                                    no_size=no_size,
                                    cat=cat,
                                    rle=rle,
                                    pack=pack,
                                    x32=x32,
                                    )
    assert rans_uncompress_4x16(compressed) == data


@pytest.mark.parametrize("test_data_file", TEST_DATA_FILES)
@pytest.mark.parametrize("order", (0, 1))
def test_rans_4x8(test_data_file: Path, order: int):
    data = test_data_file.read_bytes()
    compressed = rans_compress_4x8(data, order)
    assert rans_uncompress_4x8(compressed) == data


@pytest.mark.parametrize("test_name_file", TEST_NAME_FILES)
def test_tok3(test_name_file: Path):
    names = test_name_file.read_text().splitlines()
    compressed = tok3_encode_names(names)
    decoded_names = tok3_decode_names(compressed)
    assert names == decoded_names


def test_rans_wrong_order():
    data = b"I did not order the fly in this soup."
    # https://www.youtube.com/watch?v=1C8nl8eBoq0
    with pytest.raises(ValueError):
        rans_compress_4x8(data, 2)
