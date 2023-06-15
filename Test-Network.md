# `simplicityregtest0`

Our first public test network for Simplicity.

This requires building the [`simplicityregtest0-1.0`](https://github.com/ElementsProject/elements/releases/tag/simplicityregtest0-1.0) version of Elements or the latest [`simplicity`](https://github.com/ElementsProject/elements/tree/simplicity) Elements branch.

## Configuration

You will need to use the following `elements.conf` file (in your`.elements` directory)

```
chain=simplicityregtest0
[simplicityregtest0]
validatepegin=0
anyonecanspendaremine=0
fallbackfee=0.00004
initialfreecoins=2100000000000000
con_dyna_deploy_start=-1
con_max_block_sig_size=150
con_has_parent_chain=0
parentgenesisblockhash=NULL
daemon=1
listen=1
txindex=1
rpcport=51514
port=51515
pubkeyprefix=235
scriptprefix=75
blindedprefix=4
bech32_hrp=tex
blech32_hrp=tlq
pchmessagestart=534d5030
dynamic_epoch_length=1000
signblockscript=51210324b376dec5d9bc8eaa110dba0510f792efd65e1e10346c5425936382d663ef4351ae
connect=simplicity-test.blockstream.dev:51515
```

## Funds

You can post your testnetwork address on [libera.chat](https://libera.chat/) IRC `##simplicity` and ask for funds.

## Forks

This test network may be hard forked or reset from time to time as we deem necessary.  In particular, expect new jets to be hard forked in over time.

### simplicityregtest0-1.0

Version `simplicityregtest0-1.0` fixes a crashing bug, and hard forks in several new jets.  While this is a hard fork, it is compatible with the `simplicityregtest0`.  You do not need to redownload the chain; simply updating your client suffices.