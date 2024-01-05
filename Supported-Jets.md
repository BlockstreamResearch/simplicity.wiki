# B.1 Core Jets Support

## B.1.1 Jets for multi-bit logic

**TODO**: define bit<sub>n,m</sub>: 2<sup>n</sup> → 2

* :no_entry_sign:  - N/A or Not Needed
* :white_circle: - In Progress
* :heavy_check_mark: - Done

| Jet | 1-bit (2<sup>1</sup>) | 2-bit (2<sup>2</sup>) | 4-bit (2<sup>4</sup>) | 8-bit (2<sup>8</sup>) | 16-bit (2<sup>16</sup>) | 32-bit (2<sup>32</sup>) | 64-bit (2<sup>64</sup>) | 128-bit (2<sup>128</sup>) | 256-bit (2<sup>256</sup>) |
| ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- |
| [verify](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-1-verify) | :heavy_check_mark: | :no_entry_sign: | :no_entry_sign:  | :no_entry_sign:  | :no_entry_sign:  | :no_entry_sign: | :no_entry_sign: | :no_entry_sign: | :no_entry_sign: |
| [low](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-2-low) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [high](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-3-high) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [complement](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-4-complement) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [and](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-5-and)| :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [or](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-6-or) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [xor](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-7-xor) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [maj](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-8-maj) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [xor-xor](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-9-xor-xor) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [ch](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-10-ch) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [some](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-11-some) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [all](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-12-all) | :no_entry_sign: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [eq](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-13-eq) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [full-left-shift](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-14-full-left-shift) | :white_circle: |  |   |   |   |  |   |   |   |
| [full-right-shift](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-15-full-right-shift)] | :white_circle: |  |   |   |   |  |   |   |   |
| [leftmost](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-16-leftmost) | :white_circle: |  |   |   |   |  |   |   |   |
| [rightmost](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-17-rightmost) | :white_circle: |  |   |   |   |  |   |   |   |
| [left-pad-low](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-18-left-pad-low) | :white_circle: |  |   |   |   |  |   |   |   |
| [left-pad-high](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-19-left-pad-high) | :white_circle: |  |   |   |   |  |   |   |   |
| [left-extend](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-20-left-extend) |  |  |   |   |   |  |   |   |   |
| [right-pad-low](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-21-right-pad-low) |  |  |   |   |   |  |   |   |   |
| [right-pad-high](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-22-right-pad-high) |  |  |   |   |   |  |   |   |   |
| [right-extend](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-23-right-extend) |  |  |   |   |   |  |   |   |   |
| [right-shift-with](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-24-right-shift-with)] |  |  |   |   |   |  |   |   |   |
| [right-shift](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-25-right-shift) |  |  |   |   |   |  |   |   |   |
| [right-rotate](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-26-right-rotate) |  |  |   |   |   |  |   |   |   |
| [transpose](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-27-transpose) |  |  |   |   |   |  |   |   |   |
| [find-first-high](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-28-find-first-high) |  |  |   |   |   |  |   |   |   |
| [find-last-high](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-29-find-last-high) |  |  |   |   |   |  |   |   |   |
| [bit](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-30-bit) |  |  |   |   |   |  |   |   |   |

## B.1.2 Jets for arithmetic

| Jet | 1-bit (2<sup>1</sup>) | 2-bit (2<sup>2</sup>) | 4-bit (2<sup>4</sup>) | 8-bit (2<sup>8</sup>) | 16-bit (2<sup>16</sup>) | 32-bit (2<sup>32</sup>) | 64-bit (2<sup>64</sup>) | 128-bit (2<sup>128</sup>) | 256-bit (2<sup>256</sup>) |
| ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- |
| [one](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-1-one) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [full-add](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-2-full-add) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [add](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-3-add) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [full-increment](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-4-full-increment) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [increment](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-5-increment) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [popcount](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-6-popcount) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [full-subtract](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-7-full-subtract) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [subtract](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-8-subtract) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [negate](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-9-negate) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [full-decrement](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-10-full-decrement) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [decrement](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-11-decrement) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [full-multiply](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-12-ful-multiply) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [multiply](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-13-multiply) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [is-zero](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-14-is-zero) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [is-one](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-15-is-one) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [le (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-16-le-unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [lt (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-17-lt-unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [min (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-18-min-unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [max (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-19-max-unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [median (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-20-median-unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [div2n1n](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-21-div2n1n) |  |  |   |   |   |  |   |   |   |
| [div-mod (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-22-div-mod-unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [divide (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-23-divide-unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [modulo (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-24-modulo-unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [divides (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-25-divides-unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [eea (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-26-eea-unsigned) |  |  |   |   |   |  |   |   |   |
| [bezout (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-27-bezout-unsigned) |  |  |   |   |   |  |   |   |   |
| [gcd (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-28-gcd-unsigned) |  |  |   |   |   |  |   |   |   |
| [cofactors (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-29-cofactors-unsigned) |  |  |   |   |   |  |   |   |   |
| [lcm (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-30-lcm-unsigned) |  |  |   |   |   |  |   |   |   |
| [jacobi (unsigned)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-31-jacobi-unsigned) |  |  |   |   |   |  |   |   |   |
| [absolute-value (signed input/unsigned output)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-32-absolute-value-signed-input-unsigned-output) |  |  |   |   |   |  |   |   |   |
| [sign](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-33-sign) |  |  |   |   |   |  |   |   |   |
| [signed-le](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-34-signed-le) |  |  |   |   |   |  |   |   |   |
| [signed-lt](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-35-signed-lt) |  |  |   |   |   |  |   |   |   |
| [signed-min](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-36-signed-min) |  |  |   |   |   |  |   |   |   |
| [signed-max](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-37-signed-max) |  |  |   |   |   |  |   |   |   |
| [signed-median](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-38-signed-median) |  |  |   |   |   |  |   |   |   |
| [signed-right-shift](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-39-signed-right-shift) |  |  |   |   |   |  |   |   |   |
| [signed-divmod (unsigned denominator)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-40-signed-divmod-unsigned-denominator) |  |  |   |   |   |  |   |   |   |
| [signed-div (unsigned denominator)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-41-signed-div-unsigned-denominator) |  |  |   |   |   |  |   |   |   |
| [signed-signed-divmod (signed denominator)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-42-signed-signed-divmod-signed-denominator) |  |  |   |   |   |  |   |   |   |
| [signed-signed-div (signed denominator)](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-2-43-signed-signed-div-signed-denominator) |  |  |   |   |   |  |   |   |   |

## B.1.3 Jets for hash functions

### B.1.3.1 Jets for SHA-2

* Ctx8 := (2<sup>8</sup>)<sup><64</sup> × (2<sup>64</sup> × 2<sup>256</sup>)

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [sha-256-block](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-3-1-sha-256-block) | 2<sup>256</sup> × 2<sup>212</sup> | 2<sup>256</sup> | Yes |
| [sha-256-iv](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-3-1-sha-256-iv) | 1 | 2<sup>256</sup> | Yes |
| [sha-256-ctx-8-add](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-3-1-sha-256-ctx-8-add) | Ctx8 × (2<sup>8</sup>)<sup>2<sup>n</sup></sup> | Ctx8 | Yes |
| [sha-256-ctx-8-add-buffer-511](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-3-1-sha-256-ctx-8-add-buffer-511) | Ctx8 × (2<sup>8</sup>)<sup><512</sup> | Ctx8 | Yes |
| [sha-256-ctx-8-finalize](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-3-1-sha-256-ctx-8-finalize) | Ctx8 | 2<sup>256</sup> | Yes |
| [sha-256-ctx-8-init](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-3-1-sha-256-ctx-8-init) | 1 | Ctx8 | Yes |

### B.1.3.2 Jets for SHA-3

* X<sup>5</sup> := X × X<sup>4</sup>
* X<sup>1600</sup> := ((X<sup>64</sup>)<sup>5</sup>)<sup>5</sup>

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [sha3-zero](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-3-2-sha3-zero) | 1 | 2<sup>1600</sup> | In Progress |
| [sha3-absorb](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-3-2-sha3-absorb) | 2<sup>64</sup> × 2<sup>1600</sup> | 2<sup>1600</sup> | In Progress |
| [sha3-xor](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-3-2-sha3-xor) | 2<sup>1600</sup> × 2<sup>1600</sup> | 2<sup>1600</sup> | In Progress |
| [sha3-permute](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-3-2-sha3-permute) | 2<sup>1600</sup> | 2<sup>1600</sup> | In Progress |
| [sha3-squeeze-256](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-3-2-sha3-squeeze-256) | 2<sup>1600</sup> | 2<sup>256</sup> | In Progress |
| [sha3-squeeze-512](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-3-2-sha3-squeeze-512) | 2<sup>1600</sup> | 2<sup>512</sup> | In Progress |

### B.1.3.3 Jets for RIPEMD

### B.1.3.4 Jets for SHA-1 (RESERVED)

## B.1.4 Jets for elliptic curve functions

### B.1.4.1 Jets for secp256k1

**TODO**: Verify that all equivalent FE and Scalar inputs yield equal outputs.

* Scalar := 2<sup>256</sup>, 2<sup>129</sup> := 2 × 2<sup>128</sup>
* Finite Field Element (FE) := 2<sup>256</sup>
* Group Element (GE) := FE × FE
* Group Element Jacobian := GE × FE
* Point := 2 × FE

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [secp256k1-point-verify](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-point-verify) | ((Scalar × Point)<sup>2ⁿ</sup> × Scalar) × Point | 1 | n = 0 |
| [secp256k1-decompress](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-decompress) | Point | S(GE) | Yes |
| [secp256k1-linear-verify](https://github.com/BlockstreamResearch/simplicity/wiki/b-4-1-1-secp256k1-linear-verify) | ((Scalar × GE)<sup>2ⁿ</sup> × Scalar) × GE | 1 | n = 0 |
| [secp256k1-linear-combination](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-linear-combination) | (Scalar × GEJ)<sup>2ⁿ</sup> × Scalar | GEJ | n = 0 |
| [secp256k1-scale](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-scale)  | GEJ | GEJ | Yes |
| [secp256k1-generate](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-generate) | Scalar | GEJ | Yes |
| [secp256k1-gej-infinity](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-infinity) | 1 | GEJ | Yes |
| [secp256k1-gej-normalize](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-normalize) | GEJ | S(GE) | Yes |
| [secp256k1-gej-negate](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-negate) | GEJ | GEJ | Yes |
| [secp256k1-ge-negate](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-ge-negate) | GE | GE | Yes |
| [secp256k1-gej-double](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-double) | GEJ | GEJ | Yes |
| [secp256k1-gej-add](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-add) | GEJ × GEJ | GEJ | Yes |
| [secp256k1-gej-ge-add-ex](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-ge-add-ex) | GEJ × GEJ | FE × GEJ| Yes |
| [secp256k1-gej-ge-add](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-ge-add) | GEJ × GE | GEJ | Yes |
| [secp256k1-gej-rescale](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-rescale) | GEJ × FE | GEJ | Yes |
| [secp256k1-gej-is-infinity](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-is-infinity) | GEJ | 2 | Yes |
| [secp256k1-gej-equiv](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-equiv) | GEJ × GEJ | 2 | In Progress |
| [secp256k1-gej-ge-equiv](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-ge-equiv) | GEJ × GE | 2 | In Progress |
| [secp256k1-gej-x-equiv](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-x-equiv) | FE × GEJ | 2 | Yes |
| [secp256k1-gej-y-is-odd](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-y-is-odd) | GEJ | 2 | Yes |
| [secp256k1-gej-is-on-curve](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-is-on-curve) | GEJ | 2 | Yes |
| [secp256k1-ge-is-on-curve](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-ge-is-on-curve) | GEJ | 2 | Yes |
| [secp256k1-scalar-normalize](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-scalar-normalize) | Scalar | Scalar | Yes |
| [secp256k1-scalar-negate](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-scalar-negate) | Scalar | Scalar | Yes |
| [secp256k1-scalar-add](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-scalar-add) | Scalar × Scalar | Scalar | Yes |
| [secp256k1-scalar-square](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-scalar-square) | Scalar | Scalar | Yes |
| [secp256k1-scalar-multiply](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-scalar-multiply) | Scalar × Scalar | Scalar | Yes |
| [secp256k1-scalar-multiply-lambda](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-scalar-multiply-lambda) | Scalar | Scalar | Yes |
| [secp256k1-scalar-invert](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-scalar-invert) | Scalar | Scalar | Yes |
| [secp256k1-scalar-is-zero](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-scalar-is-zero) | Scalar | 2 | Yes |
| [secp256k1-ge-scale-lambda](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-ge-scale-lambda) | GE | GE | Yes |
| [secp256k1-gej-scale-lambda](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-gej-scale-lambda) | GEJ | GEJ | :no_entry_sign: |
| [secp256k1-scalar-split-lambda](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-scalar-split-lambda) |  | 2<sup>129</sup> × 2<sup>129</sup> | :no_entry_sign: |
| [secp256k1-short-scalar](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-short-scalar) | 2<sup>129</sup> | Scalar | :no_entry_sign: |
| [secp256k1-fe-normalize](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-fe-normalize) | FE | FE | Yes |
| [secp256k1-fe-negate](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-fe-negate) | FE | FE | Yes |
| [secp256k1-fe-add](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-fe-add) | FE × FE | FE | Yes |
| [secp256k1-fe-square](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-fe-square) | FE | FE | Yes |
| [secp256k1-fe-multiply](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-fe-multiply) | FE × FE | FE | Yes |
| [secp256k1-fe-multiply-beta](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-fe-multiply-beta) | FE | FE | Yes |
| [secp256k1-fe-invert](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-fe-invert) | FE | FE | Yes |
| [secp256k1-fe-square-root](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-fe-square-root) | FE | S(FE) | Yes |
| [secp256k1-fe-is-zero](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-fe-is-zero) | FE | 2 | Yes |
| [secp256k1-fe-is-odd](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-fe-is-odd) | FE | 2 | Yes |
| [secp256k1-fe-is-quad](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-4-1-secp256k1-fe-is-quad) | FE | 2 | Yes |

## B.1.5 Jets for digital signatures

### B.1.5.1 Jets for secp256k1 based digital signatures

* Pubkey := 2<sup>256</sup>
* Signature := 2<sup>512</sup>

| Jet | Inputs | Outputs | Can Fail | Supported |
| ------------- | ------------- | ------------- | ------------- | ------------- |
| [bip0340-schnorr-verify](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-5-1-bip0340-schnorr-verify) | (Pubkey × 2^<sup>256</sup>) × Signature | 1 | Yes | Yes |
| [bip0340-challenge-iv](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-5-1-bip0340-challenge-iv) | 1 | 2^<sup>256</sup> | No | Yes |
| [bip0340-challenge-midstate](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-5-1-bip0340-challenge-midstate) | FE x Pubkey | 2^<sup>256</sup> | No | Yes |
| [secp256k1-signature-unpack](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-5-1-secp256k1-signature-unpack) | Signature | S(FE × Scalar) | No | Yes |
| [secp256k1-Pubkey-unpack](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-5-1-secp256k1-Pubkey-unpack) | Pubkey | S(GE) | No | Yes |
| [ssecp256k1-Pubkey-unpack-neg](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-5-1-ssecp256k1-Pubkey-unpack-neg) | Pubkey | S(GE) | No | Yes |
| [secp256k1-ecdsa](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-5-1-secp256k1-ecdsa) |  |  | No | In Progress |

## B.1.6 Jets for Simplicity

### B.1.6.1 Jets for tagged hash IVs

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [iden-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-iden-commitment-tag) |  |  | No |
| [comp-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-comp-commitment-tag) |  |  | No |
| [unit-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-unit-commitment-tag) |  |  | No |
| [iden-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-iden-commitment-tag) |  |  | No |
| [injl-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-injl-commitment-tag) |  |  | No |
| [injr-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-injr-commitment-tag) |  |  | No |
| [case-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-case-commitment-tag) |  |  | No |
| [pair-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-pair-commitment-tag) |  |  | No |
| [take-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-take-commitment-tag) |  |  | No |
| [drop-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-drop-commitment-tag) |  |  | No |
| [witness-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-witness-commitment-tag) |  |  | No |
| [disconnect-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-disconnect-commitment-tag) |  |  | No |
| [fail-commitment-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-fail-commitment-tag) |  |  | No |
| [signature-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-signature-tag) | 1 | 2<sup>256</sup> | No |
| [sighash-tag](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-6-1-sighash-tag) |  |  | No |

## B.1.7 Jets for Bitcoin (without primitives)

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [parse-lock](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-7-1-parse-lock) | 2<sup>32</sup> | 2<sup>32</sup> + 2<sup>32</sup> | Yes |
| [parse-sequence](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-7-2-parse-sequence) | 2<sup>32</sup> | S(2<sup>16</sup> + 2<sup>16</sup>) | Yes |

# B.3 Elements Jets

## B.3.1 Signature Hash Modes

* Ctx8:= (2<sup>8</sup>)<sup><64</sup> × (2<sup>64</sup> × 2<sup>256</sup>)

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [sig-all-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-1-1-12-all) | 1 | 2<sup>256</sup> | Yes |
| [tx-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-2-tx-hash) | 1 | 2<sup>256</sup> | Yes |
| [tap-env-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-3-tap-env-hash) | 1 | 2<sup>256</sup> | Yes |
| [inputs-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-4-inputs-hash) | 1 | 2<sup>256</sup> | Yes |
| [outputs-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-5-outputs-hash) | 1 | 2<sup>256</sup> | Yes |
| [issuances-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-6-issuances-hash) | 1 | 2<sup>256</sup> | Yes |
| [input-utxos-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-7-input-utxos-hash) | 1 | 2<sup>256</sup> | Yes |
| [output-amounts-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-8-output-amounts-hash) | 1 | 2<sup>256</sup> | Yes |
| [output-scripts-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-9-output-scripts-hash) | 1 | 2<sup>256</sup> | Yes |
| [output-nonces-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-10-output-nonces-hash) | 1 | 2<sup>256</sup> | Yes |
| [output-range-proofs-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-11-output-range-proofs-hash) | 1 | 2<sup>256</sup> | Yes |
| [output-surjection-proofs-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-12-output-surjection-proofs-hash) | 1 | 2<sup>256</sup> | Yes |
| [input-outpoints-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-13-input-outpoints-hash) | 1 | 2<sup>256</sup> | Yes |
| [input-sequences-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-14-input-sequences-hash) | 1 | 2<sup>256</sup> | Yes |
| [input-annexes-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-15-input-annexes-hash) | 1 | 2<sup>256</sup> | Yes |
| [input-script-sigs-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-16-input-script-sigs-hash) | 1 | 2<sup>256</sup> | Yes |
| [issuance-asset-amounts-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-17-issuance-asset-amounts-hash) | 1 | 2<sup>256</sup> | Yes |
| [issuance-token-amounts](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-18-issuance-token-amounts-hash) | 1 | 2<sup>256</sup> | Yes |
| [issuance-asset-amounts-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-19-issuance-asset-amounts-hash) | 1 | 2<sup>256</sup> | Yes |
| [issuance-blinding-entropy-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-20-issuance-blinding-entropy-hash) | 1 | 2<sup>256</sup> | Yes |
| [input-amounts-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-21-input-amounts-hash) | 1 | 2<sup>256</sup> | Yes |
| [input-scripts-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-22-input-scripts-hash) | 1 | 2<sup>256</sup> | Yes |
| [tapleaf-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-23-tapleaf-hash) | 1 | 2<sup>256</sup> | Yes |
| [tappath-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-24-tappath-hash) | 1 | 2<sup>256</sup> | Yes |
| [outpoint-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-25-outpoint-hash) | Ctx8 × (S(2<sup>256</sup>) × Outpoint) | Ctx8 | Yes |
| [asset-amount-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-26-asset-amount-hash) | Ctx8 × (Asset(1) × Amount(1))) | Ctx8 | Yes |
| [nonce-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-27-nonce-hash) | Ctx8 × (S(Nonce)) | Ctx8 | Yes |
| [annex-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-28-annex-hash) | Ctx8 × (S(2<sup>256</sup>)) | Ctx8 | Yes |
| [build-tapleaf-simplicity](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-29-build-tapleaf-simplicity) | 2<sup>256</sup> | 2<sup>256</sup> | Yes |
| [build-tapbranch](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-1-30-build-tapbranch)] | 2<sup>256</sup> × 2<sup>256</sup> | 2<sup>256</sup> | Yes |

## B.3.2 Time Locks

* Height := 2<sup>32</sup>
* Time := 2<sup>32</sup>
* Distance := 2<sup>16</sup>
* Duration := 2<sup>16</sup>

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [check-lock-height](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-2-1-check-lock-height) | Height | 1 | Yes |
| [check-lock-time](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-2-2-check-lock-time)] | Time | 1 | Yes |
| [check-lock-distance](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-2-3-check-lock-distance)] | Distance | 1 | Yes |
| [check-lock-duration](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-2-4-check-lock-duration)] | Duration | 1 | Yes |
| [tx-lock-height](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-2-5-tx-lock-height) | 1 | Height | Yes |
| [tx-lock-time](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-6-lock-time)] | 1 | Time | Yes |
| [tx-lock-distance](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-2-7-tx-lock-distance) | 1 | Distance | Yes |
| [tx-lock-duration](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-2-8-tx-lock-duration) | 1 | Duration | Yes |
| [tx-is-final](https://github.com/BlockstreamResearch/simplicity/wiki/b-2-2-9-is-final) | 1 | 2 | Yes |

## B.3.3 Issuance

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [issuance](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-3-1-issuance) | Index | S(S(2)) | Yes |
| [issuance-asset](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-3-2-issuance-asset) | Index | S(S(ExplicitAsset)) | Yes |
| [issuance-token](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-3-3-issuance-token) | Index | S(S(ExplicitAsset)) | Yes |
| [issuance-entropy](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-3-4-issuance-entropy) | Index | S(S(2<sup>256</sup>)) | Yes |
| [calculate-issuance-entropy](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-3-5-calculate-issuance-entropy) | Outpoint × 2<sup>256</sup> | 2<sup>256</sup> | Yes |
| [calculate-asset](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-3-6-calculate-asset) | 2<sup>256</sup> | ExplicitAsset | Yes |
| [calculate-explicit-token](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-3-7-calculate-explicit-token) | 2<sup>256</sup> | ExplicitAsset | Yes |
| [calculate-confidential-token](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-3-8-calculate-confidential-token) | 2<sup>256</sup> | ExplicitAsset | Yes |

## B.3.4 Transaction

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [script-cmr](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-1-script-cmr) | 1 | 2<sup>256</sup> | Yes |
| [internal-key](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-2-internal-key) | 1 | Pubkey | Yes |
| [current-index](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-3-current-index) | 1 | 2<sup>32</sup> | Yes |
| [num-inputs](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-4-num-inputs) | 1 | 2<sup>32</sup> | Yes |
| [num-outputs](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-5-num-outputs) | 1 | 2<sup>32</sup> | Yes |
| [lock-time](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-6-lock-time) | 1 | Lock | Yes |
| [output-asset](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-7-output-asset) | 2<sup>32</sup> | S(Asset(1)) | Yes |
| [output-amount](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-8-output-amount) | 2<sup>32</sup> | S(Asset(1) × Amount(1)) | Yes |
| [output-nonce](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-9-output-nonce) | 2<sup>32</sup> | S(S(Nonce)) | Yes |
| [output-script-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-10-output-script-hash) | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| [output-null-datum](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-11-output-null-datum) | 2<sup>32</sup> × 2<sup>32</sup> | S(S(2<sup>2</sup> × 2<sup>256</sup> + (2 + 2<sup>4</sup>))) | Yes |
## B.3.4 Transaction

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [script-cmr](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-1-script-cmr) | 1 | 2<sup>256</sup> | Yes |
| [internal-key](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-2-internal-key) | 1 | Pubkey | Yes |
| [current-index](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-3-current-index) | 1 | 2<sup>32</sup> | Yes |
| [num-inputs](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-4-num-inputs) | 1 | 2<sup>32</sup> | Yes |
| [num-outputs](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-5-num-outputs) | 1 | 2<sup>32</sup> | Yes |
| [lock-time](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-6-lock-time) | 1 | Lock | Yes |
| [output-asset](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-7-output-asset) | 2<sup>32</sup> | S(Asset(1)) | Yes |
| [output-amount](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-8-output-amount) | 2<sup>32</sup> | S(Asset(1) × Asset(1)) | Yes |
| [output-nonce](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-9-output-nonce) | 2<sup>32</sup> | S(S(Nonce)) | Yes |
| [output-script-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-10-output-script-hash) | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| [output-null-datum](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-11-output-null-datum) | 2<sup>32</sup> × 2<sup>32</sup> | S(S(2<sup>2</sup> × 2<sup>256</sup> + (2 + 2<sup>4</sup>))) | Yes |
| [output-is-fee](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-12-output-is-fee) | Index | S(2) | Yes |
| [output-surjection-proof](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-13-output-surjection-proof) | 2<sup>32</sup> | 2<sup>256</sup> | Yes |
| [output-range-proof](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-14-output-range-proof) | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| [total-fee](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-15-total-fee) | Index | ExplicitAsset | Yes |
| [current-pegin](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-16-current-pegin) | 1 | S(2<sup>256</sup>) | Yes |
| [current-prev-outpoint](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-17-current-prev-outpoint) | 1 | Outpoint | Yes |
| [current-asset](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-18-current-asset) | 1 | Asset(1) | Yes |
| [current-amount](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-19-current-amount) | 1 | Asset(1) × Amount(1) | Yes |
| [current-script-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-20-current-script-hash) | 1 | 2<sup>256</sup> | Yes |
| [current-sequence](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-21-current-sequence) | 1 | 2<sup>32</sup> | Yes |
| [current-annex-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-22-current-annex-hash) | 1 | S(2<sup>256</sup>) | Yes |
| [current-script-sig-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-23-current-script-sig-hash) | 1 | 2<sup>256</sup> | Yes |
| [current-reissuance-blinding](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-24-current-reissuance-blinding) | 1 | S(ExplicitNonce) | Yes |
| [current-new-issuance-contract](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-25-current-new-issuance-contract) | 1 | S(2<sup>256</sup>) | Yes |
| [current-reissuance-entropy](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-26-current-reissuance-entropy) | 1 | S(2<sup>256</sup>) | Yes |
| [current-issuance-asset-amount](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-27-current-issuance-asset-amount) | 1 | S(Amount(1)) | Yes |
| [current-issuance-token-amount](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-28-current-issuance-token-amount) | 1 | S(TokenAmount(1)) | Yes |
| [current-issuance-asset-proof](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-29-current-issuance-asset-proof) | 1 | 2<sup>256</sup> | Yes |
| [current-issuance-token-proof](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-30-current-issuance-token-proof) | 1 | 2<sup>256</sup> | Yes |
| [input-pegin](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-31-input-pegin) | 2<sup>32</sup> | S(S(2<sup>256</sup>)) | Yes |
| [input-prev-outpoint](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-32-input-prev-outpoint) | 2<sup>32</sup> | S(Output) | Yes |
| [input-asset](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-33-input-asset) | 2<sup>32</sup> | S(Asset(1)) | Yes |
| [input-amount](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-34-input-amount) | 2<sup>32</sup> | S(Asset(1) × Asset(1)) | Yes |
| [input-script-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-35-input-script-hash) | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| [input-sequence](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-36-input-sequence) | 2<sup>32</sup> | S(2<sup>32</sup>) | Yes |
| [input-annex-hash](https://github.com/BlockstreamResearch/simplicity/wiki/b-3-4-37-input-annex-hash) | 2<sup>32</sup> | S(S(2<sup>

Other Jets:
* TODO
