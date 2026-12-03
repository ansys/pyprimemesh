This project uses [towncrier](https://towncrier.readthedocs.io/) and the changes for the upcoming release can be found in <https://github.com/ansys/pyprimemesh/tree/main/doc/changelog.d/>.

<!-- towncrier release notes start -->

## [0.11.1](https://github.com/ansys/pyprimemesh/releases/tag/v0.11.1) - December 03, 2026


### Added

- Feat: graphics example [#1272](https://github.com/ansys/pyprimemesh/pull/1272)
- Feat: Add USD support [#1303](https://github.com/ansys/pyprimemesh/pull/1303)
- Feat: add Path support [#1332](https://github.com/ansys/pyprimemesh/pull/1332)
- Feat: improve PrimeRuntimeError.__repr__ [#1353](https://github.com/ansys/pyprimemesh/pull/1353)


### Fixed

- Fix: Improve code quality [#1162](https://github.com/ansys/pyprimemesh/pull/1162)
- Fix: Early docker check causes crash in non docker environments [#1253](https://github.com/ansys/pyprimemesh/pull/1253)
- Fix: Add missing dependency to fix interactive examples [#1260](https://github.com/ansys/pyprimemesh/pull/1260)
- Fix: Avoid error if file does not exist in cache [#1273](https://github.com/ansys/pyprimemesh/pull/1273)
- Fix: Docs not being deployed to gh-pages [#1281](https://github.com/ansys/pyprimemesh/pull/1281)
- Fix/quadratic display [#1327](https://github.com/ansys/pyprimemesh/pull/1327)
- Fix: refactor plotter for model [#1338](https://github.com/ansys/pyprimemesh/pull/1338)
- Fix: changes from ansys-tools-common [#1352](https://github.com/ansys/pyprimemesh/pull/1352)
- Fix: Remove duplicated \`from_geometry\` method [#1354](https://github.com/ansys/pyprimemesh/pull/1354)
- Fix: graphics support for large meshes [#1357](https://github.com/ansys/pyprimemesh/pull/1357)
- Fix: Update actions [#1365](https://github.com/ansys/pyprimemesh/pull/1365)
- Fix: Group actions in dependabot updates [#1390](https://github.com/ansys/pyprimemesh/pull/1390)
- Fix: Update test to adapt to vtk changes [#1395](https://github.com/ansys/pyprimemesh/pull/1395)
- Fix: revert pre commit for ADO sync [#1400](https://github.com/ansys/pyprimemesh/pull/1400)


### Documentation

- Chore: update CHANGELOG for v0.10.0.dev30 [#1242](https://github.com/ansys/pyprimemesh/pull/1242)
- Chore: update CHANGELOG for v0.10.0 [#1243](https://github.com/ansys/pyprimemesh/pull/1243)
- Chore: update CHANGELOG for v0.10.2 [#1269](https://github.com/ansys/pyprimemesh/pull/1269)
- Docs: Adding sphinx tags [#1278](https://github.com/ansys/pyprimemesh/pull/1278)
- Chore: update CHANGELOG for v0.10.3 [#1286](https://github.com/ansys/pyprimemesh/pull/1286)
- Chore: update CHANGELOG for v0.10.4 [#1302](https://github.com/ansys/pyprimemesh/pull/1302)
- Doc: Getting Started & ecosystem links [#1304](https://github.com/ansys/pyprimemesh/pull/1304)
- Doc/fix enum inheritance [#1325](https://github.com/ansys/pyprimemesh/pull/1325)
- Doc/fix docstrings [#1326](https://github.com/ansys/pyprimemesh/pull/1326)
- Maint/dropping python 3.10 and 3.11 [#1328](https://github.com/ansys/pyprimemesh/pull/1328)
- Fix: refactor plotter [#1333](https://github.com/ansys/pyprimemesh/pull/1333)
- Chore: ADO sync 27R1 [#1367](https://github.com/ansys/pyprimemesh/pull/1367)
- Chore: update CHANGELOG for v0.10.5 [#1369](https://github.com/ansys/pyprimemesh/pull/1369)


### Dependencies

- Build(deps): bump actions/upload-artifact from 6 to 7 [#1231](https://github.com/ansys/pyprimemesh/pull/1231)
- Build(deps): bump actions/download-artifact from 7.0.0 to 8.0.0 [#1232](https://github.com/ansys/pyprimemesh/pull/1232)
- Build(deps-dev): bump ansys-sphinx-theme[autoapi] from 1.7.0 to 1.7.1 in the doc-dependencies group [#1233](https://github.com/ansys/pyprimemesh/pull/1233)
- Build(deps): bump docker/login-action from 3 to 4 [#1244](https://github.com/ansys/pyprimemesh/pull/1244)
- Build(deps): bump actions/download-artifact from 8.0.0 to 8.0.1 [#1246](https://github.com/ansys/pyprimemesh/pull/1246)
- Build(deps-dev): bump pytest-cov from 7.0.0 to 7.1.0 in the test-dependencies group [#1258](https://github.com/ansys/pyprimemesh/pull/1258)
- Build(deps): bump codecov/codecov-action from 5 to 6 [#1261](https://github.com/ansys/pyprimemesh/pull/1261)
- Build(deps): bump dependabot/fetch-metadata from 2 to 3 [#1262](https://github.com/ansys/pyprimemesh/pull/1262)
- Build(deps): bump actions/cache from 5 to 5.0.4 [#1266](https://github.com/ansys/pyprimemesh/pull/1266)
- Build(deps): bump pypa/gh-action-pypi-publish from 1.13.0 to 1.14.0 [#1267](https://github.com/ansys/pyprimemesh/pull/1267)
- Build(deps-dev): bump the test-dependencies group with 2 updates [#1270](https://github.com/ansys/pyprimemesh/pull/1270)
- Build(deps-dev): bump pyvista from 0.47.1 to 0.47.3 in the pyvista group across 1 directory [#1271](https://github.com/ansys/pyprimemesh/pull/1271)
- Build(deps): bump ansys/actions from 10 to 10.2.12 [#1274](https://github.com/ansys/pyprimemesh/pull/1274)
- Build(deps): bump actions/cache from 5.0.4 to 5.0.5 [#1275](https://github.com/ansys/pyprimemesh/pull/1275)
- Build(deps): bump actions/labeler from 6 to 6.0.1 [#1279](https://github.com/ansys/pyprimemesh/pull/1279)
- Build(deps-dev): bump sphinx-gallery from 0.20.0 to 0.21.0 in the doc-dependencies group [#1280](https://github.com/ansys/pyprimemesh/pull/1280)
- Build(deps): bump actions/labeler from 6.0.1 to 6.1.0 [#1282](https://github.com/ansys/pyprimemesh/pull/1282)
- Build(deps): bump ansys/actions from 10 to 10.3.0 [#1283](https://github.com/ansys/pyprimemesh/pull/1283)
- Build(deps-dev): bump ansys-tools-visualization-interface from 0.12.1 to 0.13.1 in the general-dependencies group [#1284](https://github.com/ansys/pyprimemesh/pull/1284)
- Build(deps-dev): bump pyvista from 0.47.3 to 0.48.0 in the pyvista group [#1285](https://github.com/ansys/pyprimemesh/pull/1285)
- Build(deps): bump docker/login-action from 4 to 4.1.0 [#1287](https://github.com/ansys/pyprimemesh/pull/1287)
- Build(deps-dev): bump pyvista from 0.48.0 to 0.48.2 in the pyvista group [#1288](https://github.com/ansys/pyprimemesh/pull/1288)
- Build(deps): bump ansys/actions from 10.3.0 to 10.3.1 [#1289](https://github.com/ansys/pyprimemesh/pull/1289)
- Build(deps-dev): bump ansys-sphinx-theme from 1.7.2 to 1.8.0 in the doc-dependencies group [#1290](https://github.com/ansys/pyprimemesh/pull/1290)
- Build(deps-dev): bump pyvista from 0.48.2 to 0.48.4 in the pyvista group across 1 directory [#1291](https://github.com/ansys/pyprimemesh/pull/1291)
- Build(deps): bump actions/checkout from 6 to 6.0.2 [#1292](https://github.com/ansys/pyprimemesh/pull/1292)
- Build(deps): bump docker/login-action from 4.1.0 to 4.2.0 [#1293](https://github.com/ansys/pyprimemesh/pull/1293)
- Build(deps-dev): bump ansys-tools-visualization-interface from 0.13.1 to 0.13.3 in the general-dependencies group [#1294](https://github.com/ansys/pyprimemesh/pull/1294)
- Build(deps): bump ansys/actions from 10.3.1 to 10.3.2 [#1295](https://github.com/ansys/pyprimemesh/pull/1295)
- Build(deps): bump codecov/codecov-action from 6.0.1 to 7.0.0 [#1305](https://github.com/ansys/pyprimemesh/pull/1305)
- Build(deps-dev): bump pytest from 9.0.3 to 9.1.0 in the test-dependencies group [#1307](https://github.com/ansys/pyprimemesh/pull/1307)
- Build(deps): bump actions/cache from 5.0.5 to 6.1.0 [#1310](https://github.com/ansys/pyprimemesh/pull/1310)
- Build(deps): bump actions/checkout from 6.0.3 to 7.0.0 [#1311](https://github.com/ansys/pyprimemesh/pull/1311)
- Build(deps-dev): bump pytest from 9.1.0 to 9.1.1 in the test-dependencies group across 1 directory [#1312](https://github.com/ansys/pyprimemesh/pull/1312)
- Build(deps-dev): bump ansys-sphinx-theme from 1.8.2 to 1.9.0 in the doc-dependencies group [#1313](https://github.com/ansys/pyprimemesh/pull/1313)
- Build(deps): bump ansys/actions from 10.3.2 to 10.3.3 [#1315](https://github.com/ansys/pyprimemesh/pull/1315)
- Build(deps): bump actions/labeler from 6.1.0 to 6.2.0 [#1316](https://github.com/ansys/pyprimemesh/pull/1316)
- Build(deps): bump docker/login-action from 4.2.0 to 4.4.0 [#1317](https://github.com/ansys/pyprimemesh/pull/1317)
- Build(deps): bump actions/checkout from 7.0.0 to 7.0.1 [#1320](https://github.com/ansys/pyprimemesh/pull/1320)
- Build(deps): bump actions/labeler from 6.2.0 to 7.0.0 [#1321](https://github.com/ansys/pyprimemesh/pull/1321)
- Build(deps): bump ansys/actions from 10.3.3 to 10.3.5 [#1322](https://github.com/ansys/pyprimemesh/pull/1322)
- Build(deps): bump pypa/gh-action-pypi-publish from 1.14.0 to 1.14.1 [#1323](https://github.com/ansys/pyprimemesh/pull/1323)
- Build(deps): bump docker/login-action from 4.4.0 to 4.5.2 [#1329](https://github.com/ansys/pyprimemesh/pull/1329)
- Build(deps-dev): bump ansys-tools-visualization-interface from 0.13.3 to 0.14.0 in the general-dependencies group [#1330](https://github.com/ansys/pyprimemesh/pull/1330)
- Build(deps-dev): bump sphinx-autodoc-typehints from 3.1.0 to 3.13.0 in the doc-dependencies group [#1331](https://github.com/ansys/pyprimemesh/pull/1331)
- Build(deps): bump pypa/gh-action-pypi-publish from 1.14.1 to 1.14.2 [#1334](https://github.com/ansys/pyprimemesh/pull/1334)
- Build(deps): bump ansys/actions from 10.3.5 to 10.3.6 [#1335](https://github.com/ansys/pyprimemesh/pull/1335)
- Build(deps): bump docker/login-action from 4.5.2 to 4.6.0 [#1336](https://github.com/ansys/pyprimemesh/pull/1336)
- Build(deps-dev): bump the doc-dependencies group with 2 updates [#1337](https://github.com/ansys/pyprimemesh/pull/1337)
- Build(deps): bump ansys/actions from 10.3.6 to 11.0.1 [#1339](https://github.com/ansys/pyprimemesh/pull/1339)
- Build(deps-dev): update flit-core requirement from <4,>=3.2 to >=3.2,<5 in the general-dependencies group [#1340](https://github.com/ansys/pyprimemesh/pull/1340)
- Build(deps): bump ansys/actions from 11.0.1 to 11.0.3 [#1346](https://github.com/ansys/pyprimemesh/pull/1346)
- Build(deps): bump pyvista/setup-headless-display-action from 4 to 5 [#1348](https://github.com/ansys/pyprimemesh/pull/1348)
- Build(deps-dev): bump sphinx-autodoc-typehints from 3.13.2 to 3.13.4 in the doc-dependencies group across 1 directory [#1349](https://github.com/ansys/pyprimemesh/pull/1349)
- Build(deps): bump ansys/actions from 11.0.3 to 11.0.5 [#1355](https://github.com/ansys/pyprimemesh/pull/1355)
- Build(deps-dev): bump joblib from 1.5.3 to 1.6.0 in the general-dependencies group [#1356](https://github.com/ansys/pyprimemesh/pull/1356)
- Build(deps): bump ansys/actions from 11.0.5 to 11.0.8 [#1359](https://github.com/ansys/pyprimemesh/pull/1359)
- Build(deps-dev): bump the doc-dependencies group across 1 directory with 2 updates [#1360](https://github.com/ansys/pyprimemesh/pull/1360), [#1389](https://github.com/ansys/pyprimemesh/pull/1389)
- Build(deps-dev): bump pyvista from 0.48.4 to 0.49.0 in the pyvista group across 1 directory [#1361](https://github.com/ansys/pyprimemesh/pull/1361)
- Build(deps-dev): bump the doc-dependencies group with 3 updates [#1366](https://github.com/ansys/pyprimemesh/pull/1366)
- Build(deps-dev): bump the general-dependencies group with 2 updates [#1368](https://github.com/ansys/pyprimemesh/pull/1368)
- Build(deps-dev): bump sphinx-autodoc-typehints from 3.13.7 to 3.13.8 in the doc-dependencies group [#1370](https://github.com/ansys/pyprimemesh/pull/1370)
- Build(deps-dev): bump nest-asyncio2 from 1.7.3 to 1.7.4 in the general-dependencies group [#1371](https://github.com/ansys/pyprimemesh/pull/1371)
- Build(deps): bump actions/upload-artifact from 7.0.1 to 7.0.2 [#1372](https://github.com/ansys/pyprimemesh/pull/1372)
- Build(deps): bump actions/download-artifact from 8.0.1 to 8.0.2 [#1373](https://github.com/ansys/pyprimemesh/pull/1373)
- Build(deps-dev): bump sphinx-autodoc-typehints from 3.13.8 to 3.13.9 in the doc-dependencies group [#1374](https://github.com/ansys/pyprimemesh/pull/1374)
- Build(deps-dev): bump pyvista from 0.49.0 to 0.49.1 in the pyvista group across 1 directory [#1375](https://github.com/ansys/pyprimemesh/pull/1375)
- Build(deps): bump pypa/gh-action-pypi-publish from 1.14.2 to 1.14.3 [#1379](https://github.com/ansys/pyprimemesh/pull/1379)
- Build(deps-dev): bump pytest from 9.1.1 to 9.2.0 in the test-dependencies group across 1 directory [#1392](https://github.com/ansys/pyprimemesh/pull/1392)
- Build(deps-dev): bump pyvista from 0.49.1 to 0.49.2 in the pyvista group across 1 directory [#1393](https://github.com/ansys/pyprimemesh/pull/1393)
- Build(deps-dev): bump sphinx-autodoc-typehints from 3.17.4 to 3.17.5 in the doc-dependencies group [#1397](https://github.com/ansys/pyprimemesh/pull/1397)


### Maintenance

- Chore: add dependabot cooldown settings [#1230](https://github.com/ansys/pyprimemesh/pull/1230)
- Maint: deploy pr docs if labelled [#1259](https://github.com/ansys/pyprimemesh/pull/1259)
- Chore: Add CODEOWNERS file [#1276](https://github.com/ansys/pyprimemesh/pull/1276)
- Chore: Update missing or outdated files [#1309](https://github.com/ansys/pyprimemesh/pull/1309), [#1324](https://github.com/ansys/pyprimemesh/pull/1324)
- Docs: Update \`\`CONTRIBUTORS.md\`\` with the latest contributors [#1314](https://github.com/ansys/pyprimemesh/pull/1314)
- Maint: cleanup docstrings [#1341](https://github.com/ansys/pyprimemesh/pull/1341)
- Chore: Update license metadata in pyproject.toml [#1347](https://github.com/ansys/pyprimemesh/pull/1347)
- Chore: add dependabot pre-commit configuration [#1383](https://github.com/ansys/pyprimemesh/pull/1383)


### Miscellaneous

- Feat: Add support for msh.h5 into lucid [#1149](https://github.com/ansys/pyprimemesh/pull/1149)
- Addition of extra argument to api from_geometry [#1181](https://github.com/ansys/pyprimemesh/pull/1181)


### Test

- Test: Add test for from_geometry [#1228](https://github.com/ansys/pyprimemesh/pull/1228)
- Chore: Move example download to Ansys tools common [#1277](https://github.com/ansys/pyprimemesh/pull/1277)

## [0.10.5](https://github.com/ansys/pyprimemesh/releases/tag/v0.10.5) - October 12, 2026


### Maintenance

- SP03- update version [#1364](https://github.com/ansys/pyprimemesh/pull/1364)


### Test

- Update from ado sync 2026 sp03 [#1350](https://github.com/ansys/pyprimemesh/pull/1350)

## [0.10.4](https://github.com/ansys/pyprimemesh/releases/tag/v0.10.4) - June 15, 2026


### Maintenance

- Ado sync for 26r1sp02 [#1298](https://github.com/ansys/pyprimemesh/pull/1298)

## [0.10.3](https://github.com/ansys/pyprimemesh/releases/tag/v0.10.3) - May 21, 2026


### Documentation

- Python 3.14 support [#1247](https://github.com/ansys/pyprimemesh/pull/1247)

## [0.10.2](https://github.com/ansys/pyprimemesh/releases/tag/v0.10.2) - April 23, 2026


### Miscellaneous

- Changes from 26R1 SP01 ADO to github [#1254](https://github.com/ansys/pyprimemesh/pull/1254)
- Fixes for both sides : import related failures [#1256](https://github.com/ansys/pyprimemesh/pull/1256)
- 26R1 ado sync for sp1 [#1264](https://github.com/ansys/pyprimemesh/pull/1264)


### Maintenance

- Correct image tag and version for sp1 [#1268](https://github.com/ansys/pyprimemesh/pull/1268)

## [0.10.1](https://github.com/ansys/pyprimemesh/releases/tag/v0.10.1) - March 24, 2026


### Documentation

- Get changes from release/0.9 and update them in release/0.10 [#1252](https://github.com/ansys/pyprimemesh/pull/1252)

## [0.10.0](https://github.com/ansys/pyprimemesh/releases/tag/v0.10.0) - March 09, 2026


### Fixed

- fix: Revert napoleon extension [#1052](https://github.com/ansys/pyprimemesh/pull/1052)
- fix: unique container name [#1057](https://github.com/ansys/pyprimemesh/pull/1057)


### Dependencies

- build(deps): bump sphinx from 8.2.1 to 8.2.3 in the doc-dependencies group [#990](https://github.com/ansys/pyprimemesh/pull/990)
- build(deps): bump ansys-sphinx-theme[autoapi] from 1.3.2 to 1.3.3 in the doc-dependencies group [#992](https://github.com/ansys/pyprimemesh/pull/992)
- build(deps): bump the test-dependencies group across 1 directory with 2 updates [#993](https://github.com/ansys/pyprimemesh/pull/993), [#1060](https://github.com/ansys/pyprimemesh/pull/1060)
- build(deps): bump ansys-sphinx-theme[autoapi] from 1.3.3 to 1.4.2 in the doc-dependencies group [#994](https://github.com/ansys/pyprimemesh/pull/994)
- build(deps): bump pytest-cov from 6.0.0 to 6.1.1 in the test-dependencies group [#996](https://github.com/ansys/pyprimemesh/pull/996)
- build(deps): bump ansys/actions from 8 to 9 [#999](https://github.com/ansys/pyprimemesh/pull/999)
- build(deps): bump the pyvista group with 2 updates [#1005](https://github.com/ansys/pyprimemesh/pull/1005), [#1021](https://github.com/ansys/pyprimemesh/pull/1021)
- build(deps): bump ansys-tools-visualization-interface from 0.8.3 to 0.9.1 in the general-dependencies group [#1006](https://github.com/ansys/pyprimemesh/pull/1006)
- build(deps): bump pyvista/setup-headless-display-action from 3 to 4 [#1011](https://github.com/ansys/pyprimemesh/pull/1011)
- build(deps): bump ansys-sphinx-theme[autoapi] from 1.4.2 to 1.4.4 in the doc-dependencies group [#1022](https://github.com/ansys/pyprimemesh/pull/1022)
- build(deps): bump ansys-sphinx-theme[autoapi] from 1.4.4 to 1.5.2 in the doc-dependencies group [#1032](https://github.com/ansys/pyprimemesh/pull/1032)


### Miscellaneous

- Feat: Integrate geometry imports [#952](https://github.com/ansys/pyprimemesh/pull/952)
- Update Dockerfile [#1015](https://github.com/ansys/pyprimemesh/pull/1015)
- fix to remove %s string while printing the server name [#1026](https://github.com/ansys/pyprimemesh/pull/1026)
- doc fix [#1033](https://github.com/ansys/pyprimemesh/pull/1033)
- Doc: create beta example folder [#1040](https://github.com/ansys/pyprimemesh/pull/1040)
- Build(deps): bump ansys/actions from 9 to 10 [#1048](https://github.com/ansys/pyprimemesh/pull/1048)
- Build(deps): bump pytest from 8.4.0 to 8.4.1 in the test-dependencies group [#1065](https://github.com/ansys/pyprimemesh/pull/1065)
- Chore: update security.md [#1068](https://github.com/ansys/pyprimemesh/pull/1068)
- Doc: adding deep wiki link [#1071](https://github.com/ansys/pyprimemesh/pull/1071)
- Build(deps): bump ansys-tools-visualization-interface from 0.9.2 to 0.10.0 in the general-dependencies group [#1073](https://github.com/ansys/pyprimemesh/pull/1073)
- Fix: wrong param in primeplotter [#1075](https://github.com/ansys/pyprimemesh/pull/1075)
- Updated the utils.py to sync ado side prime_graphics_port handling [#1081](https://github.com/ansys/pyprimemesh/pull/1081)
- Updated the version before tagging [#1089](https://github.com/ansys/pyprimemesh/pull/1089)
- Fix: release action migration [#1100](https://github.com/ansys/pyprimemesh/pull/1100)
- Doc: add graphics docs [#1102](https://github.com/ansys/pyprimemesh/pull/1102)
- Create solver_translation.rst [#1103](https://github.com/ansys/pyprimemesh/pull/1103)
- Build(deps): bump pytest-pyvista from 0.1.9 to 0.2.0 in the test-dependencies group [#1106](https://github.com/ansys/pyprimemesh/pull/1106)
- Chore: update changelog for v0.9.0 [#1111](https://github.com/ansys/pyprimemesh/pull/1111)
- Build(deps): bump the pyvista group with 2 updates [#1112](https://github.com/ansys/pyprimemesh/pull/1112), [#1125](https://github.com/ansys/pyprimemesh/pull/1125)
- Build(deps): bump numpydoc from 1.8.0 to 1.9.0 in the doc-dependencies group across 1 directory [#1114](https://github.com/ansys/pyprimemesh/pull/1114)
- Chore: update CHANGELOG for v0.9.1 [#1122](https://github.com/ansys/pyprimemesh/pull/1122)
- Build(deps): bump actions/checkout from 4 to 5 [#1124](https://github.com/ansys/pyprimemesh/pull/1124)
- Maint: upload using trusted publisher [#1127](https://github.com/ansys/pyprimemesh/pull/1127)
- Maint: fixed download stats badge [#1129](https://github.com/ansys/pyprimemesh/pull/1129)
- Increased docker run shared memory size for MPI operability [#1131](https://github.com/ansys/pyprimemesh/pull/1131)
- Build(deps): bump actions/download-artifact from 4.1.9 to 5.0.0 [#1132](https://github.com/ansys/pyprimemesh/pull/1132)
- Docs: update ``html_context`` with PyAnsys tags [#1133](https://github.com/ansys/pyprimemesh/pull/1133)
- Build(deps): bump joblib from 1.5.1 to 1.5.2 in the general-dependencies group [#1134](https://github.com/ansys/pyprimemesh/pull/1134)
- Build(deps): bump ansys-sphinx-theme[autoapi] from 1.5.3 to 1.6.0 in the doc-dependencies group [#1135](https://github.com/ansys/pyprimemesh/pull/1135)
- Build(deps): bump pypa/gh-action-pypi-publish from 1.12.4 to 1.13.0 [#1137](https://github.com/ansys/pyprimemesh/pull/1137)
- Build(deps): bump the test-dependencies group with 2 updates [#1138](https://github.com/ansys/pyprimemesh/pull/1138)
- Build(deps): bump actions/labeler from 5 to 6 [#1139](https://github.com/ansys/pyprimemesh/pull/1139)
- Maint: Use merge queue [#1141](https://github.com/ansys/pyprimemesh/pull/1141)
- Update tox.ini [#1145](https://github.com/ansys/pyprimemesh/pull/1145)
- Fix: email link in README.md [#1146](https://github.com/ansys/pyprimemesh/pull/1146)
- Fix: Avoid running vulnerabilities action on closed PRs [#1147](https://github.com/ansys/pyprimemesh/pull/1147)
- Build(deps): bump ansys-sphinx-theme[autoapi] from 1.6.0 to 1.6.1 in the doc-dependencies group [#1148](https://github.com/ansys/pyprimemesh/pull/1148)
- Chore: update CHANGELOG for v0.9.2 [#1157](https://github.com/ansys/pyprimemesh/pull/1157)
- Chore: update CHANGELOG for v0.9.3 [#1161](https://github.com/ansys/pyprimemesh/pull/1161)
- Build(deps): bump ansys-tools-visualization-interface from 0.11.0 to 0.12.0 in the general-dependencies group [#1167](https://github.com/ansys/pyprimemesh/pull/1167)
- Build(deps): bump pytest-pyvista from 0.2.0 to 0.3.0 in the test-dependencies group [#1168](https://github.com/ansys/pyprimemesh/pull/1168)
- Build(deps): bump peter-evans/create-or-update-comment from 4 to 5 [#1169](https://github.com/ansys/pyprimemesh/pull/1169)
- Build(deps): bump ansys-sphinx-theme[autoapi] from 1.6.1 to 1.6.3 in the doc-dependencies group [#1170](https://github.com/ansys/pyprimemesh/pull/1170)
- Build(deps): bump actions/download-artifact from 5.0.0 to 6.0.0 [#1172](https://github.com/ansys/pyprimemesh/pull/1172)
- Build(deps): bump actions/upload-artifact from 4 to 5 [#1173](https://github.com/ansys/pyprimemesh/pull/1173)
- CHORE:   Update missing or outdated files [#1175](https://github.com/ansys/pyprimemesh/pull/1175)
- Build(deps-dev): bump the pyvista group with 2 updates [#1176](https://github.com/ansys/pyprimemesh/pull/1176), [#1216](https://github.com/ansys/pyprimemesh/pull/1216), [#1223](https://github.com/ansys/pyprimemesh/pull/1223)
- Build(deps-dev): bump pytest from 8.4.2 to 9.0.0 in the test-dependencies group [#1177](https://github.com/ansys/pyprimemesh/pull/1177)
- Build(deps): bump actions/checkout from 5 to 6 [#1185](https://github.com/ansys/pyprimemesh/pull/1185)
- Build(deps-dev): bump the test-dependencies group across 1 directory with 2 updates [#1190](https://github.com/ansys/pyprimemesh/pull/1190)
- Chore: update CHANGELOG for v0.9.4 [#1195](https://github.com/ansys/pyprimemesh/pull/1195)
- Build(deps): bump actions/cache from 4 to 5 [#1197](https://github.com/ansys/pyprimemesh/pull/1197)
- Build(deps): bump actions/download-artifact from 6.0.0 to 7.0.0 [#1198](https://github.com/ansys/pyprimemesh/pull/1198)
- Build(deps): bump actions/upload-artifact from 5 to 6 [#1199](https://github.com/ansys/pyprimemesh/pull/1199)
- Build(deps-dev): bump the doc-dependencies group across 1 directory with 4 updates [#1201](https://github.com/ansys/pyprimemesh/pull/1201)
- Chore: update CHANGELOG for v0.8.2 [#1202](https://github.com/ansys/pyprimemesh/pull/1202)
- Updates to home page [#1207](https://github.com/ansys/pyprimemesh/pull/1207)
- Fix: Pre-commit [#1209](https://github.com/ansys/pyprimemesh/pull/1209)
- Chore: update CHANGELOG for v0.9.5 [#1211](https://github.com/ansys/pyprimemesh/pull/1211)
- Maint: Temporary disable PR doc deploy [#1214](https://github.com/ansys/pyprimemesh/pull/1214)
- Build(deps): bump the general-dependencies group across 1 directory with 2 updates [#1215](https://github.com/ansys/pyprimemesh/pull/1215)
- Doc: Fix tabs [#1217](https://github.com/ansys/pyprimemesh/pull/1217)
- Doc/fix fileio typo [#1218](https://github.com/ansys/pyprimemesh/pull/1218)
- Build(deps-dev): bump ansys-sphinx-theme[autoapi] from 1.6.4 to 1.7.0 in the doc-dependencies group [#1221](https://github.com/ansys/pyprimemesh/pull/1221)
- Build: bump ansys-api-meshing-prime [#1224](https://github.com/ansys/pyprimemesh/pull/1224)
- Added the solver_translation rst file changes [#1225](https://github.com/ansys/pyprimemesh/pull/1225)


### Documentation

- Update fileio.rst [#980](https://github.com/ansys/pyprimemesh/pull/980)
- Update index.rst [#1008](https://github.com/ansys/pyprimemesh/pull/1008), [#1023](https://github.com/ansys/pyprimemesh/pull/1023)
- Sraj/getting started [#1009](https://github.com/ansys/pyprimemesh/pull/1009)
- Maint/python 3.13 [#1018](https://github.com/ansys/pyprimemesh/pull/1018)
- Docker image [#1025](https://github.com/ansys/pyprimemesh/pull/1025)
- Update shellblcontrolstructs.py [#1027](https://github.com/ansys/pyprimemesh/pull/1027)
- Doc/changes [#1028](https://github.com/ansys/pyprimemesh/pull/1028)
- Fix docstring [#1034](https://github.com/ansys/pyprimemesh/pull/1034)
- doc: remove attributes from docs [#1035](https://github.com/ansys/pyprimemesh/pull/1035)
- fix: Avoid bad `trame-vtk` version [#1037](https://github.com/ansys/pyprimemesh/pull/1037)
- docs: remove extra colon in api docs [#1051](https://github.com/ansys/pyprimemesh/pull/1051)
- Update ci_cd.yml [#1053](https://github.com/ansys/pyprimemesh/pull/1053)
- doc: parallel gallery [#1054](https://github.com/ansys/pyprimemesh/pull/1054)
- Doc/parallel gallery [#1058](https://github.com/ansys/pyprimemesh/pull/1058)


### Maintenance

- chore: update CHANGELOG for v0.8.0 [#988](https://github.com/ansys/pyprimemesh/pull/988)
- docs: Update ``CONTRIBUTORS.md`` with the latest contributors [#995](https://github.com/ansys/pyprimemesh/pull/995), [#1045](https://github.com/ansys/pyprimemesh/pull/1045)
- Sync ADO Changes for 252 [#1010](https://github.com/ansys/pyprimemesh/pull/1010)
- Maint/migrate examples to main [#1017](https://github.com/ansys/pyprimemesh/pull/1017)
- Update LICENSE [#1019](https://github.com/ansys/pyprimemesh/pull/1019)
- chore: update CHANGELOG for v0.8.1 [#1020](https://github.com/ansys/pyprimemesh/pull/1020)
- sync up client side changes from release/release-252 [#1029](https://github.com/ansys/pyprimemesh/pull/1029)
- revert the pyproj toml file [#1031](https://github.com/ansys/pyprimemesh/pull/1031)
- maint: check vulnerabilities [#1038](https://github.com/ansys/pyprimemesh/pull/1038)
- maint: create pull_request_template.md [#1039](https://github.com/ansys/pyprimemesh/pull/1039)
- maint: deploy pr docs [#1041](https://github.com/ansys/pyprimemesh/pull/1041)
- maint: temporary numpy fix [#1050](https://github.com/ansys/pyprimemesh/pull/1050)
- Feature: enable parallel execution of example scripts before sphinx build [#1059](https://github.com/ansys/pyprimemesh/pull/1059)
- Fix: broken method links in api [#1092](https://github.com/ansys/pyprimemesh/pull/1092)
- Fix: search bar [#1113](https://github.com/ansys/pyprimemesh/pull/1113)
- Ado sync for 26R1 [#1210](https://github.com/ansys/pyprimemesh/pull/1210)
- Updates of dev version on release/0.10 branch [#1235](https://github.com/ansys/pyprimemesh/pull/1235)

## [0.9.5](https://github.com/ansys/pyprimemesh/releases/tag/v0.9.5) - January 07, 2026


### Miscellaneous

- Sync ado/252 sp4 [#1206](https://github.com/ansys/pyprimemesh/pull/1206)

## [0.9.4](https://github.com/ansys/pyprimemesh/releases/tag/v0.9.4) - December 12, 2025


### Miscellaneous

- Updates to release/0.9 [#1187](https://github.com/ansys/pyprimemesh/pull/1187)
- Changes to update the version [#1193](https://github.com/ansys/pyprimemesh/pull/1193)


### Maintenance

- Updates to docker file and connection type option for user [#1194](https://github.com/ansys/pyprimemesh/pull/1194)

## [0.9.3](https://github.com/ansys/pyprimemesh/releases/tag/v0.9.3) - September 23, 2025


### Miscellaneous

- Updates the pyproj.toml [#1158](https://github.com/ansys/pyprimemesh/pull/1158)
- Fix for search bar issue [#1160](https://github.com/ansys/pyprimemesh/pull/1160)


### Maintenance

- Update the conf.py file for pyansys tags & update the ansys-sphinx-theme version [#1159](https://github.com/ansys/pyprimemesh/pull/1159)

## [0.9.2](https://github.com/ansys/pyprimemesh/releases/tag/v0.9.2) - September 18, 2025


### Miscellaneous

- Revert the index.rst code [#1156](https://github.com/ansys/pyprimemesh/pull/1156)

## [0.9.2](https://github.com/ansys/pyprimemesh/releases/tag/v0.9.2) - September 17, 2025


### Miscellaneous

- Updates the pyproj.toml [#1158](https://github.com/ansys/pyprimemesh/pull/1158)
- Fix for search bar issue [#1160](https://github.com/ansys/pyprimemesh/pull/1160)


### Maintenance

- Update the conf.py file for pyansys tags & update the ansys-sphinx-theme version [#1159](https://github.com/ansys/pyprimemesh/pull/1159)

## [0.9.2](https://github.com/ansys/pyprimemesh/releases/tag/v0.9.2) - September 18, 2025

No significant changes.


## [0.8.2](https://github.com/ansys/pyprimemesh/releases/tag/v0.8.2) - December 15, 2025


### Documentation

- updates to release/0.8 [#1188](https://github.com/ansys/pyprimemesh/pull/1188)

## [0.8.1](https://github.com/ansys/pyprimemesh/releases/tag/v0.8.1) - May 09, 2025


### Maintenance

- updated docker image tag for SP2 changes [#997](https://github.com/ansys/pyprimemesh/pull/997)

## [0.8.1](https://github.com/ansys/pyprimemesh/releases/tag/v0.8.1) - April 29, 2025


### Dependencies

- build(deps): bump sphinx from 8.2.1 to 8.2.3 in the doc-dependencies group [#990](https://github.com/ansys/pyprimemesh/pull/990)
- build(deps): bump ansys-sphinx-theme[autoapi] from 1.3.2 to 1.3.3 in the doc-dependencies group [#992](https://github.com/ansys/pyprimemesh/pull/992)
- build(deps): bump the test-dependencies group across 1 directory with 2 updates [#993](https://github.com/ansys/pyprimemesh/pull/993)
- build(deps): bump ansys-sphinx-theme[autoapi] from 1.3.3 to 1.4.2 in the doc-dependencies group [#994](https://github.com/ansys/pyprimemesh/pull/994)
- build(deps): bump pytest-cov from 6.0.0 to 6.1.1 in the test-dependencies group [#996](https://github.com/ansys/pyprimemesh/pull/996)


### Miscellaneous

- Sync ADO changes for sp2 [#1000](https://github.com/ansys/pyprimemesh/pull/1000)
- minor fix for release/0.8.1 [#1004](https://github.com/ansys/pyprimemesh/pull/1004)


### Documentation

- Update fileio.rst [#980](https://github.com/ansys/pyprimemesh/pull/980)


### Maintenance

- chore: update CHANGELOG for v0.8.0 [#988](https://github.com/ansys/pyprimemesh/pull/988)
- updated docker image tag for SP2 changes [#997](https://github.com/ansys/pyprimemesh/pull/997)

## [0.8.0](https://github.com/ansys/pyprimemesh/releases/tag/v0.8.0) - 2025-02-27


### Dependencies

- build(deps): bump sphinx-notfound-page from 1.0.4 to 1.1.0 in the doc-dependencies group [#979](https://github.com/ansys/pyprimemesh/pull/979)
- build(deps): bump the doc-dependencies group across 1 directory with 2 updates [#983](https://github.com/ansys/pyprimemesh/pull/983)
- build(deps): bump ansys-tools-visualization-interface from 0.8.1 to 0.8.3 in the general-dependencies group [#985](https://github.com/ansys/pyprimemesh/pull/985)
- build(deps): bump the doc-dependencies group with 3 updates [#986](https://github.com/ansys/pyprimemesh/pull/986)


### Maintenance

- chore: update CHANGELOG for v0.8.0.dev0 [#978](https://github.com/ansys/pyprimemesh/pull/978)
- publishing dev to release 0.8.0 [#987](https://github.com/ansys/pyprimemesh/pull/987)

## [0.8.0.dev0](https://github.com/ansys/pyprimemesh/releases/tag/v0.8.0.dev0) - 2025-02-03


### Dependencies

- build(deps): bump ansys-tools-visualization-interface from 0.7.0 to 0.8.1 in the general-dependencies group [#967](https://github.com/ansys/pyprimemesh/pull/967)
- build(deps): bump sphinx-autodoc-typehints from 3.0.0 to 3.0.1 in the doc-dependencies group [#968](https://github.com/ansys/pyprimemesh/pull/968)


### Documentation

- Update index.rst [#974](https://github.com/ansys/pyprimemesh/pull/974)


### Maintenance

- chore: update CHANGELOG for v0.7.0 [#965](https://github.com/ansys/pyprimemesh/pull/965)
- Include ADO changes [#973](https://github.com/ansys/pyprimemesh/pull/973)

## [0.7.0](https://github.com/ansys/pyprimemesh/releases/tag/v0.7.0) - 2025-01-14


### Fixed

- fix: Error appearing in some examples while documentation building [#944](https://github.com/ansys/pyprimemesh/pull/944)


### Dependencies

- Bump ansys-sphinx-theme[autoapi] from 1.1.7 to 1.2.0 in the doc-dependencies group [#932](https://github.com/ansys/pyprimemesh/pull/932)
- Bump codecov/codecov-action from 4 to 5 [#939](https://github.com/ansys/pyprimemesh/pull/939)
- Bump ansys-sphinx-theme[autoapi] from 1.2.0 to 1.2.2 in the doc-dependencies group across 1 directory [#943](https://github.com/ansys/pyprimemesh/pull/943)
- build(deps): bump ansys-tools-visualization-interface from 0.5.0 to 0.6.0 in the general-dependencies group [#948](https://github.com/ansys/pyprimemesh/pull/948)
- build(deps): bump pytest from 8.3.3 to 8.3.4 in the test-dependencies group [#949](https://github.com/ansys/pyprimemesh/pull/949)
- build(deps): bump pyvista[trame] from 0.44.1 to 0.44.2 in the pyvista group [#950](https://github.com/ansys/pyprimemesh/pull/950)
- build(deps): bump ansys-sphinx-theme[autoapi] from 1.2.2 to 1.2.3 in the doc-dependencies group [#954](https://github.com/ansys/pyprimemesh/pull/954)
- build(deps): bump ansys-tools-visualization-interface from 0.6.0 to 0.6.2 in the general-dependencies group [#959](https://github.com/ansys/pyprimemesh/pull/959)
- build(deps): bump ansys-tools-visualization-interface from 0.6.2 to 0.7.0 in the general-dependencies group [#962](https://github.com/ansys/pyprimemesh/pull/962)
- build(deps): bump ansys-sphinx-theme[autoapi] from 1.2.4 to 1.2.6 in the doc-dependencies group [#963](https://github.com/ansys/pyprimemesh/pull/963)


### Documentation

- Update fileiostructs.py [#936](https://github.com/ansys/pyprimemesh/pull/936)
- Doc/show mini gallery [#947](https://github.com/ansys/pyprimemesh/pull/947)
- Updated Docker image [#958](https://github.com/ansys/pyprimemesh/pull/958)


### Maintenance

- Added support for creating linux based docker image [#908](https://github.com/ansys/pyprimemesh/pull/908)
- chore: update CHANGELOG for v0.7.0.dev20 [#935](https://github.com/ansys/pyprimemesh/pull/935)
- version update to 0.7.0 [#964](https://github.com/ansys/pyprimemesh/pull/964)


### Test

- build(deps): bump the doc-dependencies group across 1 directory with 2 updates [#961](https://github.com/ansys/pyprimemesh/pull/961)

## [0.7.0.dev20](https://github.com/ansys/pyprimemesh/releases/tag/v0.7.0.dev20) - 2024-11-08


### Fixed

- fix: Visualizer version [#928](https://github.com/ansys/pyprimemesh/pull/928)


### Dependencies

- Bump ansys-tools-visualization-interface from 0.4.4 to 0.4.6 in the general-dependencies group across 1 directory [#918](https://github.com/ansys/pyprimemesh/pull/918)
- Bump the doc-dependencies group across 1 directory with 4 updates [#919](https://github.com/ansys/pyprimemesh/pull/919)
- Bump ansys-tools-visualization-interface from 0.4.4 to 0.4.7 in the general-dependencies group across 1 directory [#923](https://github.com/ansys/pyprimemesh/pull/923)
- Bump ansys-sphinx-theme[autoapi] from 1.1.6 to 1.1.7 in the doc-dependencies group across 1 directory [#924](https://github.com/ansys/pyprimemesh/pull/924)
- Bump ansys-tools-visualization-interface from 0.4.7 to 0.5.0 in the general-dependencies group [#930](https://github.com/ansys/pyprimemesh/pull/930)
- Bump pytest-cov from 5.0.0 to 6.0.0 in the test-dependencies group [#931](https://github.com/ansys/pyprimemesh/pull/931)


### Documentation

- Update README.md [#917](https://github.com/ansys/pyprimemesh/pull/917)
- Update 11_solder_ball.py [#922](https://github.com/ansys/pyprimemesh/pull/922)
- Update fileio.rst [#925](https://github.com/ansys/pyprimemesh/pull/925)
- Update launch_prime.rst [#927](https://github.com/ansys/pyprimemesh/pull/927)
- Update automesh.rst [#933](https://github.com/ansys/pyprimemesh/pull/933)


### Maintenance

- chore: update CHANGELOG for v0.7.0.dev19 [#920](https://github.com/ansys/pyprimemesh/pull/920)
- updated ansys-api-meshing-prime version [#921](https://github.com/ansys/pyprimemesh/pull/921)
- MAINT: update code from ADO 0.7.0.dev20 [#934](https://github.com/ansys/pyprimemesh/pull/934)

## [0.7.0.dev19](https://github.com/ansys/pyprimemesh/releases/tag/v0.7.0.dev19) - 2024-10-21


### Added

- feat: Add solder ball example [#822](https://github.com/ansys/pyprimemesh/pull/822)
- Feat/add solder ball example [#838](https://github.com/ansys/pyprimemesh/pull/838)


### Fixed

- fix: PyVista deprecation [#899](https://github.com/ansys/pyprimemesh/pull/899)
- fix: remove extension from authors file [#906](https://github.com/ansys/pyprimemesh/pull/906)


### Dependencies

- Bump ansys/actions from 7 to 8 [#910](https://github.com/ansys/pyprimemesh/pull/910)


### Documentation

- Bump the doc-dependencies group across 1 directory with 7 updates [#889](https://github.com/ansys/pyprimemesh/pull/889)
- doc: Add quarto cheat sheet [#891](https://github.com/ansys/pyprimemesh/pull/891)
- Update 10_wheel_ground_contact_patch.py [#892](https://github.com/ansys/pyprimemesh/pull/892)
- Update version compatibility in docs [#893](https://github.com/ansys/pyprimemesh/pull/893)
- Update launch_prime.rst [#897](https://github.com/ansys/pyprimemesh/pull/897)
- Update python version [#900](https://github.com/ansys/pyprimemesh/pull/900)
- Update README.md [#902](https://github.com/ansys/pyprimemesh/pull/902)
- Update 11_solder_ball.py [#909](https://github.com/ansys/pyprimemesh/pull/909)


### Maintenance

- Update pyproject.toml [#883](https://github.com/ansys/pyprimemesh/pull/883)
- chore: update CHANGELOG for v0.7.0.dev14 [#890](https://github.com/ansys/pyprimemesh/pull/890)
- maint: Remove branch action in favor of rulesets [#898](https://github.com/ansys/pyprimemesh/pull/898)
- Create AUTHORS file [#903](https://github.com/ansys/pyprimemesh/pull/903)
- MAINT: update code form ADO 0.7.0.dev19 [#916](https://github.com/ansys/pyprimemesh/pull/916)

## [0.7.0.dev14](https://github.com/ansys/pyprimemesh/releases/tag/v0.7.0.dev14) - 2024-09-23


### Added

- Update examples.py [#791](https://github.com/ansys/pyprimemesh/pull/791)
- feat: Add contact patch example [#792](https://github.com/ansys/pyprimemesh/pull/792)
- feat: Adapt to `visualization-tool-interface` [#806](https://github.com/ansys/pyprimemesh/pull/806)
- Added example to plot [#833](https://github.com/ansys/pyprimemesh/pull/833)


### Changed

- chore: update CHANGELOG for v0.6.1 [#825](https://github.com/ansys/pyprimemesh/pull/825)


### Fixed

- Update tox.ini [#847](https://github.com/ansys/pyprimemesh/pull/847)
- fix: Example issues [#851](https://github.com/ansys/pyprimemesh/pull/851)
- fix: Main package import error [#858](https://github.com/ansys/pyprimemesh/pull/858)
- fix: Slow plotting [#861](https://github.com/ansys/pyprimemesh/pull/861)
- fix: Labeler pointing to main [#888](https://github.com/ansys/pyprimemesh/pull/888)


### Dependencies

- Bump the pyvista group with 2 updates [#829](https://github.com/ansys/pyprimemesh/pull/829)
- Bump pytest from 8.2.2 to 8.3.2 in the test-dependencies group across 1 directory [#842](https://github.com/ansys/pyprimemesh/pull/842)
- Bump ansys-tools-visualization-interface from 0.2.6 to 0.4.0 in the general-dependencies group [#849](https://github.com/ansys/pyprimemesh/pull/849)
- Bump ansys/actions from 6 to 7 [#852](https://github.com/ansys/pyprimemesh/pull/852)
- Bump ansys-tools-visualization-interface from 0.4.0 to 0.4.1 in the general-dependencies group [#868](https://github.com/ansys/pyprimemesh/pull/868)
- Bump ansys-tools-visualization-interface from 0.4.1 to 0.4.3 in the general-dependencies group [#876](https://github.com/ansys/pyprimemesh/pull/876)


### Miscellaneous

- Doc fix for add_scope [#831](https://github.com/ansys/pyprimemesh/pull/831)
- Update plotter.py [#834](https://github.com/ansys/pyprimemesh/pull/834)
- Update 10_wheel_ground_contact_patch.py [#839](https://github.com/ansys/pyprimemesh/pull/839)
- doc/cleanup examples [#841](https://github.com/ansys/pyprimemesh/pull/841)


### Maintenance

- maint: Drop 3.9 support [#846](https://github.com/ansys/pyprimemesh/pull/846)
- Update tox.ini for 251 [#848](https://github.com/ansys/pyprimemesh/pull/848)
- MAINT: update code form ADO 0.7.0.dev14 [#882](https://github.com/ansys/pyprimemesh/pull/882)

## [0.6.1](https://github.com/ansys/pyprimemesh/releases/tag/v0.6.1) - 2024-07-12


### Added

- feat: add changelog action [#746](https://github.com/ansys/pyprimemesh/pull/746)
- Add PYPRIMEMESH_CONTAINER_USER_DATA environment variable [#757](https://github.com/ansys/pyprimemesh/pull/757)


### Changed

- MAINT: Update code from ADO - 0.6.0.dev7 [#751](https://github.com/ansys/pyprimemesh/pull/751)
- MAINT: Update code from ADO - 0.6.0.dev8 [#759](https://github.com/ansys/pyprimemesh/pull/759)
- MAINT: Update code from ADO - 0.6.0.dev9 [#774](https://github.com/ansys/pyprimemesh/pull/774)
- updated version for dev9 [#778](https://github.com/ansys/pyprimemesh/pull/778)
- updated multizone.rst [#782](https://github.com/ansys/pyprimemesh/pull/782)
- maint: Add license header pre-commit hook [#784](https://github.com/ansys/pyprimemesh/pull/784)
- maint: Update deprecated PyVista import [#785](https://github.com/ansys/pyprimemesh/pull/785)
- Update multizone.rst [#786](https://github.com/ansys/pyprimemesh/pull/786)
- Maint/doc [#788](https://github.com/ansys/pyprimemesh/pull/788)
- MAINT: Update code from ADO - 0.6.0 [#790](https://github.com/ansys/pyprimemesh/pull/790)
- Maint/update beta message in docs [#801](https://github.com/ansys/pyprimemesh/pull/801)
- added deploy_changelog job [#820](https://github.com/ansys/pyprimemesh/pull/820)
- bumped api-meshing-prime to 0.1.3 [#823](https://github.com/ansys/pyprimemesh/pull/823)
- maint: upgrade version to 0.6.1 [#824](https://github.com/ansys/pyprimemesh/pull/824)


### Dependencies

- Bump dependabot/fetch-metadata from 1 to 2 [#748](https://github.com/ansys/pyprimemesh/pull/748)
- Bump the pyvista group with 2 updates [#754](https://github.com/ansys/pyprimemesh/pull/754), [#766](https://github.com/ansys/pyprimemesh/pull/766), [#779](https://github.com/ansys/pyprimemesh/pull/779), [#799](https://github.com/ansys/pyprimemesh/pull/799), [#812](https://github.com/ansys/pyprimemesh/pull/812), [#816](https://github.com/ansys/pyprimemesh/pull/816), [#821](https://github.com/ansys/pyprimemesh/pull/821)
- Bump the doc-dependencies group with 3 updates [#758](https://github.com/ansys/pyprimemesh/pull/758)
- Bump ansys/actions from 5 to 6 [#761](https://github.com/ansys/pyprimemesh/pull/761)
- Bump the test-dependencies group with 2 updates [#764](https://github.com/ansys/pyprimemesh/pull/764)
- Bump pytest from 8.2.0 to 8.2.1 in the test-dependencies group [#797](https://github.com/ansys/pyprimemesh/pull/797)
- Bump pytest from 8.2.1 to 8.2.2 in the test-dependencies group [#811](https://github.com/ansys/pyprimemesh/pull/811)


### Miscellaneous

- Update fileio.rst [#753](https://github.com/ansys/pyprimemesh/pull/753)
- Update multizone.rst [#770](https://github.com/ansys/pyprimemesh/pull/770), [#803](https://github.com/ansys/pyprimemesh/pull/803)
- doc: Add local test and doc to CONTRIBUTING guide [#783](https://github.com/ansys/pyprimemesh/pull/783)
- Use simple verbs in example titles [#796](https://github.com/ansys/pyprimemesh/pull/796)
- Update Export LS-DYNA keyword file [#800](https://github.com/ansys/pyprimemesh/pull/800)
- Update wrapper.rst [#802](https://github.com/ansys/pyprimemesh/pull/802)
- Update connections.rst [#805](https://github.com/ansys/pyprimemesh/pull/805)
- Fix link to the lucid API doc in the user guide [#809](https://github.com/ansys/pyprimemesh/pull/809)
- Doc/license [#819](https://github.com/ansys/pyprimemesh/pull/819)
