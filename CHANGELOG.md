# Changelog

## [0.7.2](https://github.com/klconsultancy/python-thermia-genesis/compare/v0.7.1...v0.7.2) (2026-12-31)


### Documentation

* record that an Enable coil can make its part absent ([#93](https://github.com/klconsultancy/python-thermia-genesis/issues/93)) ([aa25e66](https://github.com/klconsultancy/python-thermia-genesis/commit/aa25e6627d1c22b12cad437fcd5d5caaab9c16de))

## [0.7.1](https://github.com/klconsultancy/python-thermia-genesis/compare/v0.7.0...v0.7.1) (2026-12-30)


### Bug Fixes

* give a whole-number register an int from Field.round ([#94](https://github.com/klconsultancy/python-thermia-genesis/issues/94)) ([c34bbed](https://github.com/klconsultancy/python-thermia-genesis/commit/c34bbed6af6364b3217b0f7b7423c2545ecf6821))

## [0.7.0](https://github.com/klconsultancy/python-thermia-genesis/compare/v0.6.0...v0.7.0) (2026-12-30)


### Features

* export dump, GROUPS and SUBSYSTEMS as public API ([#90](https://github.com/klconsultancy/python-thermia-genesis/issues/90)) ([21b025d](https://github.com/klconsultancy/python-thermia-genesis/commit/21b025dc11615058122cf5ede233bbded2e2dc04))
* make enums and enable coils writable ([#91](https://github.com/klconsultancy/python-thermia-genesis/issues/91)) ([4bfea2d](https://github.com/klconsultancy/python-thermia-genesis/commit/4bfea2d503b1f5709d9147a8950a79576ad6d3fe))
* round a value to the register step with Field.round ([#89](https://github.com/klconsultancy/python-thermia-genesis/issues/89)) ([3cd385d](https://github.com/klconsultancy/python-thermia-genesis/commit/3cd385d4dfb494d403a89e6e42ce4362fe067e19))

## [0.6.0](https://github.com/klconsultancy/python-thermia-genesis/compare/v0.5.0...v0.6.0) (2026-11-19)


### Features

* support firmware 18.0 ([#86](https://github.com/klconsultancy/python-thermia-genesis/issues/86)) ([cb6aacc](https://github.com/klconsultancy/python-thermia-genesis/commit/cb6aacc43be230958917225ab0c07ef9520abf2c))


### Bug Fixes

* decode the power limit Smart Grid mode and the restart timer in seconds ([#85](https://github.com/klconsultancy/python-thermia-genesis/issues/85)) ([1fc1917](https://github.com/klconsultancy/python-thermia-genesis/commit/1fc1917f8a83be57e64ef7fab694cc2b75888450))


### Documentation

* record that the pump clears the alarm reset coil itself ([#75](https://github.com/klconsultancy/python-thermia-genesis/issues/75)) ([7f2a74a](https://github.com/klconsultancy/python-thermia-genesis/commit/7f2a74adad9abb092e9bce6385a98d23774183e7))

## [0.5.0](https://github.com/klconsultancy/python-thermia-genesis/compare/v0.4.0...v0.5.0) (2026-11-10)


### Features

* tell what a writable field accepts ([#68](https://github.com/klconsultancy/python-thermia-genesis/issues/68)) ([b026ff6](https://github.com/klconsultancy/python-thermia-genesis/commit/b026ff6e167c22f368dd5de5b8a2c6f52033c686))

## [0.4.0](https://github.com/klconsultancy/python-thermia-genesis/compare/v0.3.0...v0.4.0) (2026-11-10)


### Features

* write API for coils and holding registers ([#67](https://github.com/klconsultancy/python-thermia-genesis/issues/67)) ([1b15812](https://github.com/klconsultancy/python-thermia-genesis/commit/1b158122c4927f2b935dd3823123df81460159be))


### Documentation

* record that input 157 and 158 match the pump on the reference installation ([#66](https://github.com/klconsultancy/python-thermia-genesis/issues/66)) ([f562aa9](https://github.com/klconsultancy/python-thermia-genesis/commit/f562aa9ec4219a701d479a18dbc99da1587c0c8f))
* say the energy statistics roll per month ([#61](https://github.com/klconsultancy/python-thermia-genesis/issues/61)) ([0724008](https://github.com/klconsultancy/python-thermia-genesis/commit/072400839be15402235f0bdc3d3476c756a72d53))

## [0.3.0](https://github.com/klconsultancy/python-thermia-genesis/compare/v0.2.1...v0.3.0) (2026-10-25)


### Features

* map the energy statistics (input 348-397) ([#51](https://github.com/klconsultancy/python-thermia-genesis/issues/51)) ([a0bc16e](https://github.com/klconsultancy/python-thermia-genesis/commit/a0bc16e4d6be21bcdbf4563cbc822ddaa0640685))

## [0.2.1](https://github.com/klconsultancy/python-thermia-genesis/compare/v0.2.0...v0.2.1) (2026-10-25)


### Bug Fixes

* accept every modbus-connection from 4.12.3 on ([#47](https://github.com/klconsultancy/python-thermia-genesis/issues/47)) ([c17df21](https://github.com/klconsultancy/python-thermia-genesis/commit/c17df21aa27d9dac1f23c052f6f110bd77ab365c))

## [0.2.0](https://github.com/klconsultancy/python-thermia-genesis/compare/v0.1.0...v0.2.0) (2026-10-25)


### Features

* cap the length of a read with max_block_size ([#44](https://github.com/klconsultancy/python-thermia-genesis/issues/44)) ([5c4a435](https://github.com/klconsultancy/python-thermia-genesis/commit/5c4a4359d4b810e1337931f61c040135f9cfd738))
* leave out the registers a pump refuses ([#46](https://github.com/klconsultancy/python-thermia-genesis/issues/46)) ([f8fc233](https://github.com/klconsultancy/python-thermia-genesis/commit/f8fc233efff3f1aa12a84bf9d1e11ea9c62e858d))

## 0.1.0 (2026-10-25)


### Features

* add 17.1 register map with consistency test ([#5](https://github.com/klconsultancy/python-thermia-genesis/issues/5)) ([0d33c96](https://github.com/klconsultancy/python-thermia-genesis/commit/0d33c96007f2839259b0fe3184b31dfb368d20d9))
* add the thermia-genesis dump command ([#29](https://github.com/klconsultancy/python-thermia-genesis/issues/29)) ([dfb224b](https://github.com/klconsultancy/python-thermia-genesis/commit/dfb224bc3ee5e39c709c477f85736f3f1b87914a))
* add the ThermiaGenesis API with async_update ([b24031c](https://github.com/klconsultancy/python-thermia-genesis/commit/b24031ce5a51b7926ba0ea8fe0fb6d68e7fc1943))
* detect the optional parts and read only what the pump has ([#27](https://github.com/klconsultancy/python-thermia-genesis/issues/27)) ([7504e25](https://github.com/klconsultancy/python-thermia-genesis/commit/7504e253b65ab4e98573b5ef317d160fee36f98c))
* expose the firmware version ([#28](https://github.com/klconsultancy/python-thermia-genesis/issues/28)) ([abc38cc](https://github.com/klconsultancy/python-thermia-genesis/commit/abc38cca41e84591cb671f249e8d9f03ff49274d))
* map the cooling registers of firmware 17.1 ([#22](https://github.com/klconsultancy/python-thermia-genesis/issues/22)) ([0809c97](https://github.com/klconsultancy/python-thermia-genesis/commit/0809c97eb932634f5e7b46a6f6f3106202f39f9d))
* map the electric meter registers of firmware 17.1 ([#24](https://github.com/klconsultancy/python-thermia-genesis/issues/24)) ([bf929ae](https://github.com/klconsultancy/python-thermia-genesis/commit/bf929ae5cf3b084715ec971a76d6f399618e2801))
* map the heat pump unit registers of firmware 17.1 ([#18](https://github.com/klconsultancy/python-thermia-genesis/issues/18)) ([ffd9923](https://github.com/klconsultancy/python-thermia-genesis/commit/ffd99230740e901d3c9d3318ceffd9287b0bdea3))
* map the heat registers of firmware 17.1 ([#20](https://github.com/klconsultancy/python-thermia-genesis/issues/20)) ([6c24ba5](https://github.com/klconsultancy/python-thermia-genesis/commit/6c24ba54996dde8889c5081095bfeff6dfcda452))
* map the pool registers of firmware 17.1 ([#23](https://github.com/klconsultancy/python-thermia-genesis/issues/23)) ([f3a1503](https://github.com/klconsultancy/python-thermia-genesis/commit/f3a15039144b42b1cbcee8fc7b0557f9f8e3cc28))
* map the status registers and complete the 17.1 map ([#25](https://github.com/klconsultancy/python-thermia-genesis/issues/25)) ([9abd506](https://github.com/klconsultancy/python-thermia-genesis/commit/9abd5062b6853c1663282f3e47aada52286c5649))
* map the tap water registers of firmware 17.1 ([#21](https://github.com/klconsultancy/python-thermia-genesis/issues/21)) ([badbbf5](https://github.com/klconsultancy/python-thermia-genesis/commit/badbbf53503eabc1750737d104c8390a59272b27))


### Bug Fixes

* read an absent room sensor as no value ([#40](https://github.com/klconsultancy/python-thermia-genesis/issues/40)) ([2d0dbee](https://github.com/klconsultancy/python-thermia-genesis/commit/2d0dbee54d8a2c1158ec4c5d73795a3a819d615e))
* read the cooling mix valve opening at scale 100 ([#41](https://github.com/klconsultancy/python-thermia-genesis/issues/41)) ([f3afa14](https://github.com/klconsultancy/python-thermia-genesis/commit/f3afa14601dc5bee6ade657ad73290d468a204d7))


### Documentation

* cite the 17.0 and Mega 17.1 documents in two errata rows ([#38](https://github.com/klconsultancy/python-thermia-genesis/issues/38)) ([065d06e](https://github.com/klconsultancy/python-thermia-genesis/commit/065d06eb59e0e6ef416e521d8b14286afca928e6))
* detect optional subsystems from their enable coils only ([#17](https://github.com/klconsultancy/python-thermia-genesis/issues/17)) ([d306b8d](https://github.com/klconsultancy/python-thermia-genesis/commit/d306b8deecf573ea39c8116aa733c31c61d903a8))
* record field confirmations in the errata ([#42](https://github.com/klconsultancy/python-thermia-genesis/issues/42)) ([f275a4a](https://github.com/klconsultancy/python-thermia-genesis/commit/f275a4a5961a283f081a3ef05eba29a2f77236b2))
* restore the negative number examples of chapter 2 ([#39](https://github.com/klconsultancy/python-thermia-genesis/issues/39)) ([8d6b655](https://github.com/klconsultancy/python-thermia-genesis/commit/8d6b65506ab22ff9d8b51d025e3aeb8d2ab9dc14))
