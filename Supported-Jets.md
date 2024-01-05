# B.1 Core Jets Support

## B.1.1 Jets for multi-bit logic

**TODO**: define bit<sub>n,m</sub>: 2<sup>n</sup> → 2

* :no_entry_sign:  - N/A or Not Needed
* :white_circle: - In Progress
* :heavy_check_mark: - Done

| Jet | 1-bit (2<sup>1</sup>) | 2-bit (2<sup>2</sup>) | 4-bit (2<sup>4</sup>) | 8-bit (2<sup>8</sup>) | 16-bit (2<sup>16</sup>) | 32-bit (2<sup>32</sup>) | 64-bit (2<sup>64</sup>) | 128-bit (2<sup>128</sup>) | 256-bit (2<sup>256</sup>) |
| ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- |
| [verify](jet-library/b-1-1-1-verify.md) | :heavy_check_mark: | :no_entry_sign: | :no_entry_sign:  | :no_entry_sign:  | :no_entry_sign:  | :no_entry_sign: | :no_entry_sign: | :no_entry_sign: | :no_entry_sign: |
| [low](jet-library/b-1-1-2-low.md) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [high](jet-library/b-1-1-3-high.md) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [complement](jet-library/b-1-1-4-complement.md) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [and](jet-library/b-1-1-5-and.md)| :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [or](jet-library/b-1-1-6-or.md) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [xor](jet-library/b-1-1-7-xor.md) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [maj](jet-library/b-1-1-8-maj.md) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [xor-xor](jet-library/b-1-1-9-xor-xor.md) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [ch](jet-library/b-1-1-10-ch.md) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [some](jet-library/b-1-1-11-some.md) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [all](jet-library/b-1-1-12-all.md) | :no_entry_sign: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [eq](jet-library/b-1-1-13-eq.md) | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| [full-left-shift](jet-library/b-1-1-14-full-left-shift.md) | :white_circle: |  |   |   |   |  |   |   |   |
| [full-right-shift](jet-library/b-1-1-15-full-right-shift.md)] | :white_circle: |  |   |   |   |  |   |   |   |
| [leftmost](jet-library/b-1-1-16-leftmost.md) | :white_circle: |  |   |   |   |  |   |   |   |
| [rightmost](jet-library/b-1-1-17-rightmost.md) | :white_circle: |  |   |   |   |  |   |   |   |
| [left-pad-low](jet-library/b-1-1-18-left-pad-low.md) | :white_circle: |  |   |   |   |  |   |   |   |
| [left-pad-high](jet-library/b-1-1-19-left-pad-high.md) | :white_circle: |  |   |   |   |  |   |   |   |
| [left-extend](jet-library/b-1-1-20-left-extend.md) |  |  |   |   |   |  |   |   |   |
| [right-pad-low](jet-library/b-1-1-21-right-pad-low.md) |  |  |   |   |   |  |   |   |   |
| [right-pad-high](jet-library/b-1-1-22-right-pad-high.md) |  |  |   |   |   |  |   |   |   |
| [right-extend](jet-library/b-1-1-23-right-extend.md) |  |  |   |   |   |  |   |   |   |
| [right-shift-with](jet-library/b-1-1-24-right-shift-with.md)] |  |  |   |   |   |  |   |   |   |
| [right-shift](jet-library/b-1-1-25-right-shift.md) |  |  |   |   |   |  |   |   |   |
| [right-rotate](jet-library/b-1-1-26-right-rotate.md) |  |  |   |   |   |  |   |   |   |
| [transpose](jet-library/b-1-1-27-transpose.md) |  |  |   |   |   |  |   |   |   |
| [find-first-high](jet-library/b-1-1-28-find-first-high.md) |  |  |   |   |   |  |   |   |   |
| [find-last-high](jet-library/b-1-1-29-find-last-high.md) |  |  |   |   |   |  |   |   |   |
| [bit](jet-library/b-1-1-30-bit.md) |  |  |   |   |   |  |   |   |   |

## B.1.2 Jets for arithmetic

| Jet | 1-bit (2<sup>1</sup>) | 2-bit (2<sup>2</sup>) | 4-bit (2<sup>4</sup>) | 8-bit (2<sup>8</sup>) | 16-bit (2<sup>16</sup>) | 32-bit (2<sup>32</sup>) | 64-bit (2<sup>64</sup>) | 128-bit (2<sup>128</sup>) | 256-bit (2<sup>256</sup>) |
| ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- |
| [one](jet-library/b-1-2-1-one.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [full-add](jet-library/b-1-2-2-full-add.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [add](jet-library/b-1-2-3-add.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [full-increment](jet-library/b-1-2-4-full-increment.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [increment](jet-library/b-1-2-5-increment.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [popcount](jet-library/b-1-2-6-popcount.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [full-subtract](jet-library/b-1-2-7-full-subtract.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [subtract](jet-library/b-1-2-8-subtract.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [negate](jet-library/b-1-2-9-negate.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [full-decrement](jet-library/b-1-2-10-full-decrement.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [decrement](jet-library/b-1-2-11-decrement.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [full-multiply](jet-library/b-1-2-12-ful-multiply.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [multiply](jet-library/b-1-2-13-multiply.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [is-zero](jet-library/b-1-2-14-is-zero.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [is-one](jet-library/b-1-2-15-is-one.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [le (unsigned)](jet-library/b-1-2-16-le-unsigned.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [lt (unsigned)](jet-library/b-1-2-17-lt-unsigned.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [min (unsigned)](jet-library/b-1-2-18-min-unsigned.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [max (unsigned)](jet-library/b-1-2-19-max-unsigned.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [median (unsigned)](jet-library/b-1-2-20-median-unsigned.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [div2n1n](jet-library/b-1-2-21-div2n1n.md) |  |  |   |   |   |  |   |   |   |
| [div-mod (unsigned)](jet-library/b-1-2-22-div-mod-unsigned.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [divide (unsigned)](jet-library/b-1-2-23-divide-unsigned.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [modulo (unsigned)](jet-library/b-1-2-24-modulo-unsigned.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [divides (unsigned)](jet-library/b-1-2-25-divides-unsigned.md) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| [eea (unsigned)](jet-library/b-1-2-26-eea-unsigned.md) |  |  |   |   |   |  |   |   |   |
| [bezout (unsigned)](jet-library/b-1-2-27-bezout-unsigned.md) |  |  |   |   |   |  |   |   |   |
| [gcd (unsigned)](jet-library/b-1-2-28-gcd-unsigned.md) |  |  |   |   |   |  |   |   |   |
| [cofactors (unsigned)](jet-library/b-1-2-29-cofactors-unsigned.md) |  |  |   |   |   |  |   |   |   |
| [lcm (unsigned)](jet-library/b-1-2-30-lcm-unsigned.md) |  |  |   |   |   |  |   |   |   |
| [jacobi (unsigned)](jet-library/b-1-2-31-jacobi-unsigned.md) |  |  |   |   |   |  |   |   |   |
| [absolute-value (signed input/unsigned output)](jet-library/b-1-2-32-absolute-value-signed-input-unsigned-output.md) |  |  |   |   |   |  |   |   |   |
| [sign](jet-library/b-1-2-33-sign.md) |  |  |   |   |   |  |   |   |   |
| [signed-le](jet-library/b-1-2-34-signed-le.md) |  |  |   |   |   |  |   |   |   |
| [signed-lt](jet-library/b-1-2-35-signed-lt.md) |  |  |   |   |   |  |   |   |   |
| [signed-min](jet-library/b-1-2-36-signed-min.md) |  |  |   |   |   |  |   |   |   |
| [signed-max](jet-library/b-1-2-37-signed-max.md) |  |  |   |   |   |  |   |   |   |
| [signed-median](jet-library/b-1-2-38-signed-median.md) |  |  |   |   |   |  |   |   |   |
| [signed-right-shift](jet-library/b-1-2-39-signed-right-shift.md) |  |  |   |   |   |  |   |   |   |
| [signed-divmod (unsigned denominator)](jet-library/b-1-2-40-signed-divmod-unsigned-denominator.md) |  |  |   |   |   |  |   |   |   |
| [signed-div (unsigned denominator)](jet-library/b-1-2-41-signed-div-unsigned-denominator.md) |  |  |   |   |   |  |   |   |   |
| [signed-signed-divmod (signed denominator)](jet-library/b-1-2-42-signed-signed-divmod-signed-denominator.md) |  |  |   |   |   |  |   |   |   |
| [signed-signed-div (signed denominator)](jet-library/b-1-2-43-signed-signed-div-signed-denominator.md) |  |  |   |   |   |  |   |   |   |

## B.1.3 Jets for hash functions

### B.1.3.1 Jets for SHA-2

* Ctx8 := (2<sup>8</sup>)<sup><64</sup> × (2<sup>64</sup> × 2<sup>256</sup>)

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [sha-256-block](jet-library/b-1-3-1-sha-256-block.md) | 2<sup>256</sup> × 2<sup>212</sup> | 2<sup>256</sup> | Yes |
| [sha-256-iv](jet-library/b-1-3-1-sha-256-iv.md) | 1 | 2<sup>256</sup> | Yes |
| [sha-256-ctx-8-add](jet-library/b-1-3-1-sha-256-ctx-8-add.md) | Ctx8 × (2<sup>8</sup>)<sup>2<sup>n</sup></sup> | Ctx8 | Yes |
| [sha-256-ctx-8-add-buffer-511](jet-library/b-1-3-1-sha-256-ctx-8-add-buffer-511) | Ctx8 × (2<sup>8</sup>)<sup><512</sup> | Ctx8 | Yes |
| [sha-256-ctx-8-finalize](jet-library/b-1-3-1-sha-256-ctx-8-finalize.md) | Ctx8 | 2<sup>256</sup> | Yes |
| [sha-256-ctx-8-init](jet-library/b-1-3-1-sha-256-ctx-8-init.md) | 1 | Ctx8 | Yes |

### B.1.3.2 Jets for SHA-3

* X<sup>5</sup> := X × X<sup>4</sup>
* X<sup>1600</sup> := ((X<sup>64</sup>)<sup>5</sup>)<sup>5</sup>

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [sha3-zero](jet-library/b-1-3-2-sha3-zero.md) | 1 | 2<sup>1600</sup> | In Progress |
| [sha3-absorb](jet-library/b-1-3-2-sha3-absorb.md) | 2<sup>64</sup> × 2<sup>1600</sup> | 2<sup>1600</sup> | In Progress |
| [sha3-xor](jet-library/b-1-3-2-sha3-xor.md) | 2<sup>1600</sup> × 2<sup>1600</sup> | 2<sup>1600</sup> | In Progress |
| [sha3-permute](jet-library/b-1-3-2-sha3-permute.md) | 2<sup>1600</sup> | 2<sup>1600</sup> | In Progress |
| [sha3-squeeze-256](jet-library/b-1-3-2-sha3-squeeze-256.md) | 2<sup>1600</sup> | 2<sup>256</sup> | In Progress |
| [sha3-squeeze-512](jet-library/b-1-3-2-sha3-squeeze-512.md) | 2<sup>1600</sup> | 2<sup>512</sup> | In Progress |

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
| [secp256k1-point-verify](jet-library/b-1-4-1-secp256k1-point-verify.md) | ((Scalar × Point)<sup>2ⁿ</sup> × Scalar) × Point | 1 | n = 0 |
| [secp256k1-decompress](jet-library/b-1-4-1-secp256k1-decompress.md) | Point | S(GE) | Yes |
| [secp256k1-linear-verify](jet-library/b-4-1-1-secp256k1-linear-verify.md) | ((Scalar × GE)<sup>2ⁿ</sup> × Scalar) × GE | 1 | n = 0 |
| [secp256k1-linear-combination](jet-library/b-1-4-1-secp256k1-linear-combination.md) | (Scalar × GEJ)<sup>2ⁿ</sup> × Scalar | GEJ | n = 0 |
| [secp256k1-scale](jet-library/b-1-4-1-secp256k1-scale.md)  | GEJ | GEJ | Yes |
| [secp256k1-generate](jet-library/b-1-4-1-secp256k1-generate.md) | Scalar | GEJ | Yes |
| [secp256k1-gej-infinity](jet-library/b-1-4-1-secp256k1-gej-infinity.md) | 1 | GEJ | Yes |
| [secp256k1-gej-normalize](jet-library/b-1-4-1-secp256k1-gej-normalize.md) | GEJ | S(GE) | Yes |
| [secp256k1-gej-negate](jet-library/b-1-4-1-secp256k1-gej-negate) | GEJ | GEJ | Yes |
| [secp256k1-ge-negate](jet-library/b-1-4-1-secp256k1-ge-negate.md) | GE | GE | Yes |
| [secp256k1-gej-double](jet-library/b-1-4-1-secp256k1-gej-double.md) | GEJ | GEJ | Yes |
| [secp256k1-gej-add](jet-library/b-1-4-1-secp256k1-gej-add.md) | GEJ × GEJ | GEJ | Yes |
| [secp256k1-gej-ge-add-ex](jet-library/b-1-4-1-secp256k1-gej-ge-add-ex.md) | GEJ × GEJ | FE × GEJ| Yes |
| [secp256k1-gej-ge-add](jet-library/b-1-4-1-secp256k1-gej-ge-add.md) | GEJ × GE | GEJ | Yes |
| [secp256k1-gej-rescale](jet-library/b-1-4-1-secp256k1-gej-rescale.md) | GEJ × FE | GEJ | Yes |
| [secp256k1-gej-is-infinity](jet-library/b-1-4-1-secp256k1-gej-is-infinity.md) | GEJ | 2 | Yes |
| [secp256k1-gej-equiv](jet-library/b-1-4-1-secp256k1-gej-equiv.md) | GEJ × GEJ | 2 | In Progress |
| [secp256k1-gej-ge-equiv](jet-library/b-1-4-1-secp256k1-gej-ge-equiv.md) | GEJ × GE | 2 | In Progress |
| [secp256k1-gej-x-equiv](jet-library/b-1-4-1-secp256k1-gej-x-equiv.md) | FE × GEJ | 2 | Yes |
| [secp256k1-gej-y-is-odd](jet-library/b-1-4-1-secp256k1-gej-y-is-odd.md) | GEJ | 2 | Yes |
| [secp256k1-gej-is-on-curve](jet-library/b-1-4-1-secp256k1-gej-is-on-curve.md) | GEJ | 2 | Yes |
| [secp256k1-ge-is-on-curve](jet-library/b-1-4-1-secp256k1-ge-is-on-curve.md) | GEJ | 2 | Yes |
| [secp256k1-scalar-normalize](jet-library/b-1-4-1-secp256k1-scalar-normalize.md) | Scalar | Scalar | Yes |
| [secp256k1-scalar-negate](jet-library/b-1-4-1-secp256k1-scalar-negate.md) | Scalar | Scalar | Yes |
| [secp256k1-scalar-add](jet-library/b-1-4-1-secp256k1-scalar-add.md) | Scalar × Scalar | Scalar | Yes |
| [secp256k1-scalar-square](jet-library/b-1-4-1-secp256k1-scalar-square.md) | Scalar | Scalar | Yes |
| [secp256k1-scalar-multiply](jet-library/b-1-4-1-secp256k1-scalar-multiply.md) | Scalar × Scalar | Scalar | Yes |
| [secp256k1-scalar-multiply-lambda](jet-library/b-1-4-1-secp256k1-scalar-multiply-lambda.md) | Scalar | Scalar | Yes |
| [secp256k1-scalar-invert](jet-library/b-1-4-1-secp256k1-scalar-invert.md) | Scalar | Scalar | Yes |
| [secp256k1-scalar-is-zero](jet-library/b-1-4-1-secp256k1-scalar-is-zero.md) | Scalar | 2 | Yes |
| [secp256k1-ge-scale-lambda](jet-library/b-1-4-1-secp256k1-ge-scale-lambda.md) | GE | GE | Yes |
| [secp256k1-gej-scale-lambda](jet-library/b-1-4-1-secp256k1-gej-scale-lambda.md) | GEJ | GEJ | :no_entry_sign: |
| [secp256k1-scalar-split-lambda](jet-library/b-1-4-1-secp256k1-scalar-split-lambda.md) |  | 2<sup>129</sup> × 2<sup>129</sup> | :no_entry_sign: |
| [secp256k1-short-scalar](jet-library/b-1-4-1-secp256k1-short-scalar.md) | 2<sup>129</sup> | Scalar | :no_entry_sign: |
| [secp256k1-fe-normalize](jet-library/b-1-4-1-secp256k1-fe-normalize.md) | FE | FE | Yes |
| [secp256k1-fe-negate](jet-library/b-1-4-1-secp256k1-fe-negate.md) | FE | FE | Yes |
| [secp256k1-fe-add](jet-library/b-1-4-1-secp256k1-fe-add.md) | FE × FE | FE | Yes |
| [secp256k1-fe-square](jet-library/b-1-4-1-secp256k1-fe-square.md) | FE | FE | Yes |
| [secp256k1-fe-multiply](jet-library/b-1-4-1-secp256k1-fe-multiply.md) | FE × FE | FE | Yes |
| [secp256k1-fe-multiply-beta](jet-library/b-1-4-1-secp256k1-fe-multiply-beta.md) | FE | FE | Yes |
| [secp256k1-fe-invert](jet-library/b-1-4-1-secp256k1-fe-invert.md) | FE | FE | Yes |
| [secp256k1-fe-square-root](jet-library/b-1-4-1-secp256k1-fe-square-root.md) | FE | S(FE) | Yes |
| [secp256k1-fe-is-zero](jet-library/b-1-4-1-secp256k1-fe-is-zero) | FE | 2 | Yes |
| [secp256k1-fe-is-odd](jet-library/b-1-4-1-secp256k1-fe-is-odd.md) | FE | 2 | Yes |
| [secp256k1-fe-is-quad](jet-library/b-1-4-1-secp256k1-fe-is-quad.md) | FE | 2 | Yes |

## B.1.5 Jets for digital signatures

### B.1.5.1 Jets for secp256k1 based digital signatures

* Pubkey := 2<sup>256</sup>
* Signature := 2<sup>512</sup>

| Jet | Inputs | Outputs | Can Fail | Supported |
| ------------- | ------------- | ------------- | ------------- | ------------- |
| [bip0340-schnorr-verify](jet-library/b-1-5-1-bip0340-schnorr-verify.md) | (Pubkey × 2^<sup>256</sup>) × Signature | 1 | Yes | Yes |
| [bip0340-challenge-iv](jet-library/b-1-5-1-bip0340-challenge-iv.md) | 1 | 2^<sup>256</sup> | No | Yes |
| [bip0340-challenge-midstate](jet-library/b-1-5-1-bip0340-challenge-midstate.md) | FE x Pubkey | 2^<sup>256</sup> | No | Yes |
| [secp256k1-signature-unpack](jet-library/b-1-5-1-secp256k1-signature-unpack.md) | Signature | S(FE × Scalar) | No | Yes |
| [secp256k1-Pubkey-unpack](jet-library/b-1-5-1-secp256k1-Pubkey-unpack.md) | Pubkey | S(GE) | No | Yes |
| [ssecp256k1-Pubkey-unpack-neg](jet-library/b-1-5-1-ssecp256k1-Pubkey-unpack-neg.md) | Pubkey | S(GE) | No | Yes |
| [secp256k1-ecdsa](jet-library/b-1-5-1-secp256k1-ecdsa.md) |  |  | No | In Progress |

## B.1.6 Jets for Simplicity

### B.1.6.1 Jets for tagged hash IVs

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [iden-commitment-tag](jet-library/b-1-6-1-iden-commitment-tag.md) |  |  | No |
| [comp-commitment-tag](jet-library/b-1-6-1-comp-commitment-tag.md) |  |  | No |
| [unit-commitment-tag](jet-library/b-1-6-1-unit-commitment-tag.md) |  |  | No |
| [iden-commitment-tag](jet-library/b-1-6-1-iden-commitment-tag.md) |  |  | No |
| [injl-commitment-tag](jet-library/b-1-6-1-injl-commitment-tag.md) |  |  | No |
| [injr-commitment-tag](jet-library/b-1-6-1-injr-commitment-tag.md) |  |  | No |
| [case-commitment-tag](jet-library/b-1-6-1-case-commitment-tag.md) |  |  | No |
| [pair-commitment-tag](jet-library/b-1-6-1-pair-commitment-tag.md) |  |  | No |
| [take-commitment-tag](jet-library/b-1-6-1-take-commitment-tag.md) |  |  | No |
| [drop-commitment-tag](jet-library/b-1-6-1-drop-commitment-tag.md) |  |  | No |
| [witness-commitment-tag](jet-library/b-1-6-1-witness-commitment-tag.md) |  |  | No |
| [disconnect-commitment-tag](jet-library/b-1-6-1-disconnect-commitment-tag.md) |  |  | No |
| [fail-commitment-tag](jet-library/b-1-6-1-fail-commitment-tag.md) |  |  | No |
| [signature-tag](jet-library/b-1-6-1-signature-tag.md) | 1 | 2<sup>256</sup> | No |
| [sighash-tag](jet-library/b-1-6-1-sighash-tag.md) |  |  | No |

## B.1.7 Jets for Bitcoin (without primitives)

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [parse-lock](jet-library/b-1-7-1-parse-lock.md) | 2<sup>32</sup> | 2<sup>32</sup> + 2<sup>32</sup> | Yes |
| [parse-sequence](jet-library/b-1-7-2-parse-sequence.md) | 2<sup>32</sup> | S(2<sup>16</sup> + 2<sup>16</sup>) | Yes |

# B.3 Elements Jets

## B.3.1 Signature Hash Modes

* Ctx8:= (2<sup>8</sup>)<sup><64</sup> × (2<sup>64</sup> × 2<sup>256</sup>)

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [sig-all-hash](jet-library/b-1-1-12-all.md) | 1 | 2<sup>256</sup> | Yes |
| [tx-hash](jet-library/b-3-1-2-tx-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [tap-env-hash](jet-library/b-3-1-3-tap-env-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [inputs-hash](jet-library/b-3-1-4-inputs-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [outputs-hash](jet-library/b-3-1-5-outputs-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [issuances-hash](jet-library/b-3-1-6-issuances-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [input-utxos-hash](jet-library/b-3-1-7-input-utxos-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [output-amounts-hash](jet-library/b-3-1-8-output-amounts-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [output-scripts-hash](jet-library/b-3-1-9-output-scripts-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [output-nonces-hash](jet-library/b-3-1-10-output-nonces-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [output-range-proofs-hash](jet-library/b-3-1-11-output-range-proofs-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [output-surjection-proofs-hash](jet-library/b-3-1-12-output-surjection-proofs-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [input-outpoints-hash](jet-library/b-3-1-13-input-outpoints-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [input-sequences-hash](jet-library/b-3-1-14-input-sequences-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [input-annexes-hash](jet-library/b-3-1-15-input-annexes-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [input-script-sigs-hash](jet-library/b-3-1-16-input-script-sigs-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [issuance-asset-amounts-hash](jet-library/b-3-1-17-issuance-asset-amounts-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [issuance-token-amounts](jet-library/b-3-1-18-issuance-token-amounts-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [issuance-asset-amounts-hash](jet-library/b-3-1-19-issuance-asset-amounts-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [issuance-blinding-entropy-hash](jet-library/b-3-1-20-issuance-blinding-entropy-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [input-amounts-hash](jet-library/b-3-1-21-input-amounts-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [input-scripts-hash](jet-library/b-3-1-22-input-scripts-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [tapleaf-hash](jet-library/b-3-1-23-tapleaf-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [tappath-hash](jet-library/b-3-1-24-tappath-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [outpoint-hash](jet-library/b-3-1-25-outpoint-hash.md) | Ctx8 × (S(2<sup>256</sup>) × Outpoint) | Ctx8 | Yes |
| [asset-amount-hash](jet-library/b-3-1-26-asset-amount-hash.md) | Ctx8 × (Asset(1) × Amount(1))) | Ctx8 | Yes |
| [nonce-hash](jet-library/b-3-1-27-nonce-hash.md) | Ctx8 × (S(Nonce)) | Ctx8 | Yes |
| [annex-hash](jet-library/b-3-1-28-annex-hash.md) | Ctx8 × (S(2<sup>256</sup>)) | Ctx8 | Yes |
| [build-tapleaf-simplicity](jet-library/b-3-1-29-build-tapleaf-simplicity.md) | 2<sup>256</sup> | 2<sup>256</sup> | Yes |
| [build-tapbranch](jet-library/b-3-1-30-build-tapbranch.md)] | 2<sup>256</sup> × 2<sup>256</sup> | 2<sup>256</sup> | Yes |

## B.3.2 Time Locks

* Height := 2<sup>32</sup>
* Time := 2<sup>32</sup>
* Distance := 2<sup>16</sup>
* Duration := 2<sup>16</sup>

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [check-lock-height](jet-library/b-3-2-1-check-lock-height.md) | Height | 1 | Yes |
| [check-lock-time](jet-library/b-3-2-2-check-lock-time.md)] | Time | 1 | Yes |
| [check-lock-distance](jet-library/b-3-2-3-check-lock-distance.md)] | Distance | 1 | Yes |
| [check-lock-duration](jet-library/b-3-2-4-check-lock-duration.md)] | Duration | 1 | Yes |
| [tx-lock-height](jet-library/b-3-2-5-tx-lock-height.md) | 1 | Height | Yes |
| [tx-lock-time](jet-library/b-3-4-6-lock-time.md)] | 1 | Time | Yes |
| [tx-lock-distance](jet-library/b-3-2-7-tx-lock-distance.md) | 1 | Distance | Yes |
| [tx-lock-duration](jet-library/b-3-2-8-tx-lock-duration.md) | 1 | Duration | Yes |
| [tx-is-final](jet-library/b-2-2-9-is-final.md) | 1 | 2 | Yes |

## B.3.3 Issuance

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [issuance](jet-library/b-3-3-1-issuance.md) | Index | S(S(2)) | Yes |
| [issuance-asset](jet-library/b-3-3-2-issuance-asset.md) | Index | S(S(ExplicitAsset)) | Yes |
| [issuance-token](jet-library/b-3-3-3-issuance-token.md) | Index | S(S(ExplicitAsset)) | Yes |
| [issuance-entropy](jet-library/b-3-3-4-issuance-entropy.md) | Index | S(S(2<sup>256</sup>)) | Yes |
| [calculate-issuance-entropy](jet-library/b-3-3-5-calculate-issuance-entropy.md) | Outpoint × 2<sup>256</sup> | 2<sup>256</sup> | Yes |
| [calculate-asset](jet-library/b-3-3-6-calculate-asset.md) | 2<sup>256</sup> | ExplicitAsset | Yes |
| [calculate-explicit-token](jet-library/b-3-3-7-calculate-explicit-token.md) | 2<sup>256</sup> | ExplicitAsset | Yes |
| [calculate-confidential-token](jet-library/b-3-3-8-calculate-confidential-token.md) | 2<sup>256</sup> | ExplicitAsset | Yes |

## B.3.4 Transaction

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [script-cmr](jet-library/b-3-4-1-script-cmr.md) | 1 | 2<sup>256</sup> | Yes |
| [internal-key](jet-library/b-3-4-2-internal-key.md) | 1 | Pubkey | Yes |
| [current-index](jet-library/b-3-4-3-current-index.md) | 1 | 2<sup>32</sup> | Yes |
| [num-inputs](jet-library/b-3-4-4-num-inputs.md) | 1 | 2<sup>32</sup> | Yes |
| [num-outputs](jet-library/b-3-4-5-num-outputs.md) | 1 | 2<sup>32</sup> | Yes |
| [lock-time](jet-library/b-3-4-6-lock-time.md) | 1 | Lock | Yes |
| [output-asset](jet-library/b-3-4-7-output-asset.md) | 2<sup>32</sup> | S(Asset(1)) | Yes |
| [output-amount](jet-library/b-3-4-8-output-amount.md) | 2<sup>32</sup> | S(Asset(1) × Amount(1)) | Yes |
| [output-nonce](jet-library/b-3-4-9-output-nonce.md) | 2<sup>32</sup> | S(S(Nonce)) | Yes |
| [output-script-hash](jet-library/b-3-4-10-output-script-hash.md) | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| [output-null-datum](jet-library/b-3-4-11-output-null-datum.md) | 2<sup>32</sup> × 2<sup>32</sup> | S(S(2<sup>2</sup> × 2<sup>256</sup> + (2 + 2<sup>4</sup>))) | Yes |
## B.3.4 Transaction

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| [script-cmr](jet-library/b-3-4-1-script-cmr.md) | 1 | 2<sup>256</sup> | Yes |
| [internal-key](jet-library/b-3-4-2-internal-key.md) | 1 | Pubkey | Yes |
| [current-index](jet-library/b-3-4-3-current-index.md) | 1 | 2<sup>32</sup> | Yes |
| [num-inputs](jet-library/b-3-4-4-num-inputs.md) | 1 | 2<sup>32</sup> | Yes |
| [num-outputs](jet-library/b-3-4-5-num-outputs.md) | 1 | 2<sup>32</sup> | Yes |
| [lock-time](jet-library/b-3-4-6-lock-time.md) | 1 | Lock | Yes |
| [output-asset](jet-library/b-3-4-7-output-asset.md) | 2<sup>32</sup> | S(Asset(1)) | Yes |
| [output-amount](jet-library/b-3-4-8-output-amount.md) | 2<sup>32</sup> | S(Asset(1) × Asset(1)) | Yes |
| [output-nonce](jet-library/b-3-4-9-output-nonce.md) | 2<sup>32</sup> | S(S(Nonce)) | Yes |
| [output-script-hash](jet-library/b-3-4-10-output-script-hash.md) | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| [output-null-datum](jet-library/b-3-4-11-output-null-datum.md) | 2<sup>32</sup> × 2<sup>32</sup> | S(S(2<sup>2</sup> × 2<sup>256</sup> + (2 + 2<sup>4</sup>))) | Yes |
| [output-is-fee](jet-library/b-3-4-12-output-is-fee.md) | Index | S(2) | Yes |
| [output-surjection-proof](jet-library/b-3-4-13-output-surjection-proof.md) | 2<sup>32</sup> | 2<sup>256</sup> | Yes |
| [output-range-proof](jet-library/b-3-4-14-output-range-proof.md) | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| [total-fee](jet-library/b-3-4-15-total-fee.md) | Index | ExplicitAsset | Yes |
| [current-pegin](jet-library/b-3-4-16-current-pegin.md) | 1 | S(2<sup>256</sup>) | Yes |
| [current-prev-outpoint](jet-library/b-3-4-17-current-prev-outpoint.md) | 1 | Outpoint | Yes |
| [current-asset](jet-library/b-3-4-18-current-asset.md) | 1 | Asset(1) | Yes |
| [current-amount](jet-library/b-3-4-19-current-amount.md) | 1 | Asset(1) × Amount(1) | Yes |
| [current-script-hash](jet-library/b-3-4-20-current-script-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [current-sequence](jet-library/b-3-4-21-current-sequence.md) | 1 | 2<sup>32</sup> | Yes |
| [current-annex-hash](jet-library/b-3-4-22-current-annex-hash.md) | 1 | S(2<sup>256</sup>) | Yes |
| [current-script-sig-hash](jet-library/b-3-4-23-current-script-sig-hash.md) | 1 | 2<sup>256</sup> | Yes |
| [current-reissuance-blinding](jet-library/b-3-4-24-current-reissuance-blinding.md) | 1 | S(ExplicitNonce) | Yes |
| [current-new-issuance-contract](jet-library/b-3-4-25-current-new-issuance-contract.md) | 1 | S(2<sup>256</sup>) | Yes |
| [current-reissuance-entropy](jet-library/b-3-4-26-current-reissuance-entropy.md) | 1 | S(2<sup>256</sup>) | Yes |
| [current-issuance-asset-amount](jet-library/b-3-4-27-current-issuance-asset-amount.md) | 1 | S(Amount(1)) | Yes |
| [current-issuance-token-amount](jet-library/b-3-4-28-current-issuance-token-amount.md) | 1 | S(TokenAmount(1)) | Yes |
| [current-issuance-asset-proof](jet-library/b-3-4-29-current-issuance-asset-proof.md) | 1 | 2<sup>256</sup> | Yes |
| [current-issuance-token-proof](jet-library/b-3-4-30-current-issuance-token-proof.md) | 1 | 2<sup>256</sup> | Yes |
| [input-pegin](jet-library/b-3-4-31-input-pegin.md) | 2<sup>32</sup> | S(S(2<sup>256</sup>)) | Yes |
| [input-prev-outpoint](jet-library/b-3-4-32-input-prev-outpoint.md) | 2<sup>32</sup> | S(Output) | Yes |
| [input-asset](jet-library/b-3-4-33-input-asset.md) | 2<sup>32</sup> | S(Asset(1)) | Yes |
| [input-amount](jet-library/b-3-4-34-input-amount.md) | 2<sup>32</sup> | S(Asset(1) × Asset(1)) | Yes |
| [input-script-hash](jet-library/b-3-4-35-input-script-hash.md) | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| [input-sequence](jet-library/b-3-4-36-input-sequence.md) | 2<sup>32</sup> | S(2<sup>32</sup>) | Yes |
| [input-annex-hash](jet-library/b-3-4-37-input-annex-hash.md) | 2<sup>32</sup> | S(S(2<sup>

Other Jets:
* TODO
