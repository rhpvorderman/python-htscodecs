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


from typing import Iterable


from ._htscodecs import (
    DEFAULT_FLAGS,
    DEFAULT_LEVEL,
    DEFAULT_ORDER,
    DEFAULT_USE_ARITH,
    RANS_FLAG_CAT,
    RANS_FLAG_NOSZ,
    RANS_FLAG_PACK,
    RANS_FLAG_RLE,
    RANS_FLAG_STRIPE,
    RANS_FLAG_X32,
    arith_compress_flags,
    arith_uncompress,
    htscodecs_version,
    rans_compress_4x16_flags,
    rans_compress_4x8,
    rans_uncompress_4x16,
    rans_uncompress_4x8,
    tok3_decode_names_block,
    tok3_encode_names_block,
)
from ._version import __version__, __version_tuple__

__all__ = [
    "__version__",
    "__version_tuple__",
    "DEFAULT_FLAGS",
    "DEFAULT_LEVEL",
    "DEFAULT_ORDER",
    "DEFAULT_USE_ARITH",
    "RANS_FLAG_CAT",
    "RANS_FLAG_NOSZ",
    "RANS_FLAG_PACK",
    "RANS_FLAG_RLE",
    "RANS_FLAG_STRIPE",
    "arith_compress",
    "arith_compress_flags",
    "arith_uncompress",
    "htscodecs_version",
    "rans_compress_4x16",
    "rans_compress_4x16_flags",
    "rans_compress_4x8",
    "rans_uncompress_4x16",
    "rans_uncompress_4x8",
    "tok3_decode_names",
    "tok3_decode_names_block",
    "tok3_encode_names",
    "tok3_encode_names_block",
]


def _add_to_flags(current_flags: int, flag_constant: int, boolean: bool):
    if boolean:
        return current_flags | flag_constant
    else:
        return current_flags & ~flag_constant


def rans_4x16_flags(
        order: int = DEFAULT_ORDER,
        x32: bool = bool(DEFAULT_FLAGS & RANS_FLAG_X32),
        stripe: int = DEFAULT_FLAGS >> 8,
        no_size: bool = bool(DEFAULT_FLAGS & RANS_FLAG_NOSZ),
        cat: bool = bool(DEFAULT_FLAGS & RANS_FLAG_CAT),
        rle: bool = bool(DEFAULT_FLAGS & RANS_FLAG_RLE),
        pack: bool = bool(DEFAULT_FLAGS & RANS_FLAG_PACK),
) -> int:
    if order not in (0, 1):
        raise ValueError("order must be 0 or 1")
    flags = DEFAULT_FLAGS
    flags |= order
    if stripe:
        flags |= RANS_FLAG_STRIPE
        flags |= (stripe << 8)
    _add_to_flags(flags, RANS_FLAG_X32, x32)
    _add_to_flags(flags, RANS_FLAG_NOSZ, no_size)
    _add_to_flags(flags, RANS_FLAG_CAT, cat)
    _add_to_flags(flags, RANS_FLAG_RLE, rle)
    _add_to_flags(flags, RANS_FLAG_PACK, pack)
    return flags


def rans_compress_4x16(
        data: bytes, /,
        order: int = DEFAULT_ORDER,
        x32: bool = bool(DEFAULT_FLAGS & RANS_FLAG_X32),
        stripe: int = DEFAULT_FLAGS >> 8,
        no_size: bool = bool(DEFAULT_FLAGS & RANS_FLAG_NOSZ),
        cat: bool = bool(DEFAULT_FLAGS & RANS_FLAG_CAT),
        rle: bool = bool(DEFAULT_FLAGS & RANS_FLAG_RLE),
        pack: bool = bool(DEFAULT_FLAGS & RANS_FLAG_PACK),
) -> bytes:
    flags = rans_4x16_flags(
        order=order,
        x32=x32,
        stripe=stripe,
        no_size=no_size,
        cat=cat,
        rle=rle,
        pack=pack)
    return rans_compress_4x16_flags(data, flags)


def arith_compress(
        data: bytes, /,
        stripe: int = DEFAULT_FLAGS >> 8,
        no_size: bool = bool(DEFAULT_FLAGS & RANS_FLAG_NOSZ),
        cat: bool = bool(DEFAULT_FLAGS & RANS_FLAG_CAT),
        rle: bool = bool(DEFAULT_FLAGS & RANS_FLAG_RLE),
        pack: bool = bool(DEFAULT_FLAGS & RANS_FLAG_PACK),
) -> bytes:
    flags = rans_4x16_flags(
        x32=False,
        stripe=stripe,
        no_size=no_size,
        cat=cat,
        rle=rle,
        pack=pack
    )
    return arith_compress_flags(data, flags)


def tok3_encode_names(
        names: Iterable[str],
        level: int = DEFAULT_LEVEL,
        use_arith: bool = bool(DEFAULT_USE_ARITH),
) -> bytes:
    # Create NULL byte-terminated names
    name_block = "\x00".join(names) + "\x00"
    return tok3_encode_names_block(name_block, level=level, use_arith=use_arith)


def tok3_decode_names(encoded_names: bytes) -> list[str]:
    name_block: str = tok3_decode_names_block(encoded_names)
    name_block = name_block.rstrip("\x00")
    return name_block.split("\x00")
