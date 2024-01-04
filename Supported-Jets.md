# B.1 Core Jets Support

## B.1.1 Jets for multi-bit logic

**TODO**: define bit<sub>n,m</sub>: 2<sup>n</sup> → 2

* :no_entry_sign:  - N/A or Not Needed
* :white_circle: - In Progress
* :heavy_check_mark: - Done

| Jet | 1-bit (2<sup>1</sup>) | 2-bit (2<sup>2</sup>) | 4-bit (2<sup>4</sup>) | 8-bit (2<sup>8</sup>) | 16-bit (2<sup>16</sup>) | 32-bit (2<sup>32</sup>) | 64-bit (2<sup>64</sup>) | 128-bit (2<sup>128</sup>) | 256-bit (2<sup>256</sup>) |
| ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- |
| verify | :heavy_check_mark: | :no_entry_sign: | :no_entry_sign:  | :no_entry_sign:  | :no_entry_sign:  | :no_entry_sign: | :no_entry_sign: | :no_entry_sign: | :no_entry_sign: |
| low | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| high | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| complement | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| and| :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| or | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| xor | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| maj | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| xor3 | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| ch | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| some | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| all | :no_entry_sign: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| eq | :white_circle: |  |  | :heavy_check_mark:  | :heavy_check_mark:  | :heavy_check_mark: | :heavy_check_mark: |   |   |
| full-left-shift | :white_circle: |  |   |   |   |  |   |   |   |
| full-right-shift | :white_circle: |  |   |   |   |  |   |   |   |
| leftmost | :white_circle: |  |   |   |   |  |   |   |   |
| rightmost | :white_circle: |  |   |   |   |  |   |   |   |
| left-pad-low | :white_circle: |  |   |   |   |  |   |   |   |
| left-pad-high | :white_circle: |  |   |   |   |  |   |   |   |
| left-extend |  |  |   |   |   |  |   |   |   |
| right-pad-low |  |  |   |   |   |  |   |   |   |
| right-pad-high |  |  |   |   |   |  |   |   |   |
| right-extend |  |  |   |   |   |  |   |   |   |
| left-shift-with |  |  |   |   |   |  |   |   |   |
| left-shift |  |  |   |   |   |  |   |   |   |
| right-shift-with |  |  |   |   |   |  |   |   |   |
| right-shift |  |  |   |   |   |  |   |   |   |
| left-rotate |  |  |   |   |   |  |   |   |   |
| right-rotate |  |  |   |   |   |  |   |   |   |
| transpose |  |  |   |   |   |  |   |   |   |
| find-first-high |  |  |   |   |   |  |   |   |   |
| find-last-high |  |  |   |   |   |  |   |   |   |
| bit |  |  |   |   |   |  |   |   |   |

## B.1.2 Jets for arithmetic

| Jet | 1-bit (2<sup>1</sup>) | 2-bit (2<sup>2</sup>) | 4-bit (2<sup>4</sup>) | 8-bit (2<sup>8</sup>) | 16-bit (2<sup>16</sup>) | 32-bit (2<sup>32</sup>) | 64-bit (2<sup>64</sup>) | 128-bit (2<sup>128</sup>) | 256-bit (2<sup>256</sup>) |
| ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------- |
| one |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| full-add |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| add |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| full-increment |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| increment |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| popcount |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| full-subtract |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| subtract |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| negate |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| full-decrement|  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| decrement |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| full-multiply |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| multiply |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| is-zero |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| is-one |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| le (unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| lt (unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| min (unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| max (unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| median (unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| div2n1n |  |  |   |   |   |  |   |   |   |
| div-mod (unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| divide (unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| modulo (unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| divides (unsigned) |  |  |  | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: |  |  |
| eea (unsigned) |  |  |   |   |   |  |   |   |   |
| bezout (unsigned) |  |  |   |   |   |  |   |   |   |
| gcd (unsigned) |  |  |   |   |   |  |   |   |   |
| cofactors (unsigned) |  |  |   |   |   |  |   |   |   |
| lcm (unsigned) |  |  |   |   |   |  |   |   |   |
| jacobi (unsigned) |  |  |   |   |   |  |   |   |   |
| absolute-value (signed input/unsigned output) |  |  |   |   |   |  |   |   |   |
| sign |  |  |   |   |   |  |   |   |   |
| signed-le |  |  |   |   |   |  |   |   |   |
| signed-lt |  |  |   |   |   |  |   |   |   |
| signed-min |  |  |   |   |   |  |   |   |   |
| signed-max |  |  |   |   |   |  |   |   |   |
| signed-median |  |  |   |   |   |  |   |   |   |
| signed-right-shift |  |  |   |   |   |  |   |   |   |
| signed-divmod (unsigned denominator) |  |  |   |   |   |  |   |   |   |
| signed-div (unsigned denominator) |  |  |   |   |   |  |   |   |   |
| signed-signed-divmod (signed denominator) |  |  |   |   |   |  |   |   |   |
| signed-signed-div (signed denominator) |  |  |   |   |   |  |   |   |   |

## B.1.3 Jets for hash functions

### B.1.3.1 Jets for SHA-2

* Ctx8 := (2<sup>8</sup>)<sup><64</sup> × (2<sup>64</sup> × 2<sup>256</sup>)

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| sha-256-block | 2<sup>256</sup> × 2<sup>212</sup> | 2<sup>256</sup> | Yes |
| sha-256-iv | 1 | 2<sup>256</sup> | Yes |
| sha-256-ctx-8-add | Ctx8 × (2<sup>8</sup>)<sup>2<sup>n</sup></sup> | Ctx8 | Yes |
| sha-256-ctx-8-add-buffer-511 | Ctx8 × (2<sup>8</sup>)<sup><512</sup> | Ctx8 | Yes |
| sha-256-ctx-8-finalize | Ctx8 | 2<sup>256</sup> | Yes |
| sha-256-ctx-8-init | 1 | Ctx8 | Yes |

### B.1.3.2 Jets for SHA-3

* X<sup>5</sup> := X × X<sup>4</sup>
* X<sup>1600</sup> := ((X<sup>64</sup>)<sup>5</sup>)<sup>5</sup>

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| sha3-zero | 1 | 2<sup>1600</sup> | In Progress |
| sha3-absorb | 2<sup>64</sup> × 2<sup>1600</sup> | 2<sup>1600</sup> | In Progress |
| sha3-xor | 2<sup>1600</sup> × 2<sup>1600</sup> | 2<sup>1600</sup> | In Progress |
| sha3-permute | 2<sup>1600</sup> | 2<sup>1600</sup> | In Progress |
| sha3-squeeze-256 | 2<sup>1600</sup> | 2<sup>256</sup> | In Progress |
| sha3-squeeze-512 | 2<sup>1600</sup> | 2<sup>512</sup> | In Progress |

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
| secp256k1-point-verify | ((Scalar × Point)<sup>2ⁿ</sup> × Scalar) × Point | 1 | n = 0 |
| secp256k1-decompress | Point | S(GE) | Yes |
| secp256k1-linear-verify | ((Scalar × GE)<sup>2ⁿ</sup> × Scalar) × GE | 1 | n = 0 |
| secp256k1-linear-combination | (Scalar × GEJ)<sup>2ⁿ</sup> × Scalar | GEJ | n = 0 |
| secp256k1-scale  | GEJ | GEJ | Yes |
| secp256k1-generate | Scalar | GEJ | Yes |
| secp256k1-gej-infinity | 1 | GEJ | Yes |
| secp256k1-gej-normalize | GEJ | S(GE) | Yes |
| secp256k1-gej-negate | GEJ | GEJ | Yes |
| secp256k1-ge-negate | GE | GE | Yes |
| secp256k1-gej-double | GEJ | GEJ | Yes |
| secp256k1-gej-add | GEJ × GEJ | GEJ | Yes |
| secp256k1-gej-ge-add-ex | GEJ × GEJ | FE × GEJ| Yes |
| secp256k1-gej-ge-add | GEJ × GE | GEJ | Yes |
| secp256k1-gej-rescale | GEJ × FE | GEJ | Yes |
| secp256k1-gej-is-infinity | GEJ | 2 | Yes |
| secp256k1-gej-equiv | GEJ × GEJ | 2 | In Progress |
| secp256k1-gej-ge-equiv | GEJ × GE | 2 | In Progress |
| secp256k1-gej-x-equiv | FE × GEJ | 2 | Yes |
| secp256k1-gej-y-is-odd | GEJ | 2 | Yes |
| secp256k1-gej-is-on-curve | GEJ | 2 | Yes |
| secp256k1-ge-is-on-curve | GEJ | 2 | Yes |
| secp256k1-scalar-normalize | Scalar | Scalar | Yes |
| secp256k1-scalar-negate | Scalar | Scalar | Yes |
| secp256k1-scalar-add | Scalar × Scalar | Scalar | Yes |
| secp256k1-scalar-square | Scalar | Scalar | Yes |
| secp256k1-scalar-multiply | Scalar × Scalar | Scalar | Yes |
| secp256k1-scalar-multiply-lambda | Scalar | Scalar | Yes |
| secp256k1-scalar-invert | Scalar | Scalar | Yes |
| secp256k1-scalar-is-zero | Scalar | 2 | Yes |
| secp256k1-ge-scale-lambda | GE | GE | Yes |
| secp256k1-gej-scale-lambda | GEJ | GEJ | :no_entry_sign: |
| secp256k1-scalar-split-lambda |  | 2<sup>129</sup> × 2<sup>129</sup> | :no_entry_sign: |
| secp256k1-short-scalar | 2<sup>129</sup> | Scalar | :no_entry_sign: |
| secp256k1-fe-normalize | FE | FE | Yes |
| secp256k1-fe-negate | FE | FE | Yes |
| secp256k1-fe-add | FE × FE | FE | Yes |
| secp256k1-fe-square | FE | FE | Yes |
| secp256k1-fe-multiply | FE × FE | FE | Yes |
| secp256k1-fe-multiply-beta | FE | FE | Yes |
| secp256k1-fe-invert | FE | FE | Yes |
| secp256k1-fe-square-root | FE | S(FE) | Yes |
| secp256k1-fe-is-zero | FE | 2 | Yes |
| secp256k1-fe-is-odd | FE | 2 | Yes |
| secp256k1-fe-is-quad | FE | 2 | Yes |

## B.1.5 Jets for digital signatures

### B.1.5.1 Jets for secp256k1 based digital signatures

* Pubkey := 2<sup>256</sup>
* Signature := 2<sup>512</sup>

| Jet | Inputs | Outputs | Can Fail | Supported |
| ------------- | ------------- | ------------- | ------------- | ------------- |
| bip0340-schnorr-verify |(Pubkey × 2<sup>256</sup>) × Signature | 1 | Yes  | Yes |
| bip0340-challenge-iv | 1 | 2<sup>256</sup> | No  | Yes |
| bip0340-challenge-midstate | FE x Pubkey | 2<sup>256</sup> | No  | Yes |
| secp256k1-signature-unpack | Signature | S(FE × Scalar) | No  | Yes |
| secp256k1-Pubkey-unpack | Pubkey | S(GE) | No  | Yes |
| ssecp256k1-Pubkey-unpack-neg | Pubkey | S(GE) | No  | Yes |
| secp256k1-ecdsa |  |  | No  | In Progress |

## B.1.6 Jets for Simplicity

### B.1.6.1 Jets for tagged hash IVs

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| iden-commitment-tag |  |  | No |
| comp-commitment-tag |  |  | No |
| unit-commitment-tag |  |  | No |
| iden-commitment-tag |  |  | No |
| injl-commitment-tag |  |  | No |
| injr-commitment-tag |  |  | No |
| case-commitment-tag |  |  | No |
| pair-commitment-tag |  |  | No |
| take-commitment-tag |  |  | No |
| drop-commitment-tag |  |  | No |
| witness-commitment-tag |  |  | No |
| disconnect-commitment-tag |  |  | No |
| fail-commitment-tag |  |  | No |
| signature-tag | 1 | 2<sup>256</sup> | No |
| sighash-tag |  |  | No |

## B.1.7 Jets for Bitcoin (without primitives)

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| parse-lock | 2<sup>32</sup> | 2<sup>32</sup> + 2<sup>32</sup> | Yes |
| parse-sequence | 2<sup>32</sup> | S(2<sup>16</sup> + 2<sup>16</sup>) | Yes |

# B.3 Elements Jets

## B.3.1 Signature Hash Modes

* Ctx8:= (2<sup>8</sup>)<sup><64</sup> × (2<sup>64</sup> × 2<sup>256</sup>)

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| sig-all-hash | 1 | 2<sup>256</sup> | Yes |
| tx-hash | 1 | 2<sup>256</sup> | Yes |
| tap-env-hash | 1 | 2<sup>256</sup> | Yes |
| inputs-hash | 1 | 2<sup>256</sup> | Yes |
| outputs-hash | 1 | 2<sup>256</sup> | Yes |
| issuances-hash | 1 | 2<sup>256</sup> | Yes |
| input-utxos-hash | 1 | 2<sup>256</sup> | Yes |
| output-amounts-hash | 1 | 2<sup>256</sup> | Yes |
| output-scripts-hash | 1 | 2<sup>256</sup> | Yes |
| output-nonces-hash | 1 | 2<sup>256</sup> | Yes |
| output-range-proofs-hash | 1 | 2<sup>256</sup> | Yes |
| output-surjection-proofs-hash | 1 | 2<sup>256</sup> | Yes |
| input-outpoints-hash | 1 | 2<sup>256</sup> | Yes |
| input-sequences-hash | 1 | 2<sup>256</sup> | Yes |
| input-annexes-hash | 1 | 2<sup>256</sup> | Yes |
| input-script-sigs-hash | 1 | 2<sup>256</sup> | Yes |
| issuance-asset-amounts-hash | 1 | 2<sup>256</sup> | Yes |
| issuance-token-amounts-hash | 1 | 2<sup>256</sup> | Yes |
| issuance-range-proofs-hash | 1 | 2<sup>256</sup> | Yes |
| issuance-blinding-entropy-hash | 1 | 2<sup>256</sup> | Yes |
| input-amounts-hash | 1 | 2<sup>256</sup> | Yes |
| input-scripts-hash | 1 | 2<sup>256</sup> | Yes |
| tapleaf-hash | 1 | 2<sup>256</sup> | Yes |
| tappath-hash | 1 | 2<sup>256</sup> | Yes |
| outpoint-hash | Ctx8 × (S(2<sup>256</sup>) × Outpoint) | Ctx8 | Yes |
| asset-amount-hash | Ctx8 × (Asset(1) × Amount(1)) | Ctx8 | Yes |
| nonce-hash | Ctx8 × (S(Nonce)) | Ctx8 | Yes |
| annex-hash | Ctx8 × (S(2<sup>256</sup>)) | Ctx8 | Yes |
| build-tapleaf-simplicity | 2<sup>256</sup> | 2<sup>256</sup> | Yes |
| build-tapbranch | 2<sup>256</sup> × 2<sup>256</sup> | 2<sup>256</sup> | Yes |

## B.3.2 Time Locks

* Height := 2<sup>32</sup>
* Time := 2<sup>32</sup>
* Distance := 2<sup>16</sup>
* Duration := 2<sup>16</sup>

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| check-lock-height | Height | 1 | Yes |
| check-lock-time | Time | 1 | Yes |
| check-lock-distance | Distance | 1 | Yes |
| check-lock-duration | Duration | 1 | Yes |
| tx-lock-height | 1 | Height | Yes |
| tx-lock-time | 1 | Time | Yes |
| tx-lock-distance | 1 | Distance | Yes |
| tx-lock-duration | 1 | Duration | Yes |
| tx-is-final | 1 | 2 | Yes |

## B.3.3 Issuance

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| issuance | Index | S(S(2)) | Yes |
| issuance-asset | Index | S(S(ExplicitAsset)) | Yes |
| issuance-token | Index | S(S(ExplicitAsset)) | Yes |
| issuance-entropy | Index | S(S(2<sup>256</sup>)) | Yes |
| calculate-issuance-entropy | Outpoint × 2<sup>256</sup> | 2<sup>256</sup> | Yes |
| calculate-asset | 2<sup>256</sup> | ExplicitAsset | Yes |
| calculate-explicit-token | 2<sup>256</sup> | ExplicitAsset | Yes |
| calculate-confidential-token | 2<sup>256</sup> | ExplicitAsset | Yes |

## B.3.4 Transaction

| Jet | Inputs | Outputs | Supported |
| ------------- | ------------- | ------------- | ------------- |
| script-cmr | 1| 2<sup>256</sup> | Yes |
| internal-key | 1 | Pubkey | Yes |
| current-index | 1| 2<sup>32</sup> | Yes |
| num-inputs | 1 | 2<sup>32</sup> | Yes |
| num-outputs | 1 | 2<sup>32</sup> | Yes |
| lock-time | 1 | Lock | Yes |
| output-asset | 2<sup>32</sup> | S(Asset(1)) | Yes |
| output-amount | 2<sup>32</sup> | S(Asset(1) × Amount(1)) | Yes |
| output-nonce | 2<sup>32</sup>| S(S(Nonce)) | Yes |
| output-script-hash | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| output-null-datum | 2<sup>32</sup> × 2<sup>32</sup> | S(S(2<sup>2</sup> × 2<sup>256</sup> + (2 + 2<sup>4</sup>))) | Yes |
| output-is-fee | Index | S(2) | Yes |
| output-surjection-proof| 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| output-range-proof | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| total-fee | Index | ExplicitAsset | Yes |
| current-pegin | 1 | S(2<sup>256</sup>) | Yes |
| current-prev-outpoint | 1 | Outpoint | Yes |
| current-asset | 1 | Asset(1) | Yes |
| current-amount | 1 | Asset(1) × Amount(1) | Yes |
| current-script-hash | 1 | 2<sup>256</sup> | Yes |
| current-sequence | 1 | 2<sup>32</sup> | Yes |
| current-annex-hash | 1 | S(2<sup>256</sup>) | Yes |
| current-script-sig-hash | 1 | 2<sup>256</sup> | Yes |
| current-reissuance-blinding | 1 | S(ExplicitNonce) | Yes |
| current-new-issuance-contract | 1 | S(2<sup>256</sup>) | Yes |
| current-reissuance-entropy | 1 | S(2<sup>256</sup>) | Yes |
| current-issuance-asset-amount | 1 | S(Amount(1)) | Yes |
| current-issuance-token-amount | 1 | S(TokenAmount(1)) | Yes |
| current-issuance-asset-proof | 1 | 2<sup>256</sup> | Yes |
| current-issuance-token-proof | 1| 2<sup>256</sup> | Yes |
| input-pegin | 2<sup>32</sup> | S(S(2<sup>256</sup>)) | Yes |
| input-prev-outpoint | 2<sup>32</sup> | S(Output) | Yes |
| input-asset | 2<sup>32</sup> | S(Asset(1)) | Yes |
| input-amount | 2<sup>32</sup> | S(Asset(1) × Amount(1)) | Yes |
| input-script-hash | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| input-sequence | 2<sup>32</sup> | S(2<sup>32</sup>) | Yes |
| input-annex-hash | 2<sup>32</sup> | S(S(2<sup>256</sup>)) | Yes |
| input-script-sig-hash | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| reissuance-blinding | 2<sup>32</sup> | S(S(ExplicitNonce)) | Yes |
| new-issuance-contract | 2<sup>32</sup> | S(S(2<sup>256</sup>)) | Yes |
| reissuance-entropy | 2<sup>32</sup> | S(S(2<sup>256</sup>)) | Yes |
| issuance-asset-amount | 2<sup>32</sup> | S(S(Amount(1))) | Yes |
| issuance-token-amount | 2<sup>32</sup> | S(S(TokenAmount(1))) | Yes |
| issuance-asset-proof | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| issuance-token-proof | 2<sup>32</sup> | S(2<sup>256</sup>) | Yes |
| tapleaf-version | 1 | 2<sup>8</sup>  | Yes |
| tapbranch | 2<sup>8</sup> | S(2<sup>256</sup>) | Yes |
| version | 1 | 2<sup>32</sup> | Yes |
| genesis-block-hash | 1 | 2<sup>256</sup> | Yes |

Other Jets:
* TODO
