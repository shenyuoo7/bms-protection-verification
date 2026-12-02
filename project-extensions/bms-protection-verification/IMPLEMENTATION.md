# BMS C1 undervoltage and recovery evidence

This report compares four observed steady stages with the undervoltage requirements in [C1 hardware tests section 4.2](https://github.com/LibreSolar/bms-c1/blob/7c2dcc1c4f266ce2a977c386ddaa4319f1ed1095/testing/v0.3/README.md). A synthesized ThingSet :85 response supplies the active cell voltages and rErrorFlags. The report checks the minimum configured cell voltage, UV bit 0 from [bms_common.h](https://github.com/LibreSolar/bms-firmware/blob/main/include/bms/bms_common.h), and a separate discharge-path observation. An unrelated fault invalidates attribution. The report detects an early clear within the hysteresis window.

The input carries trip/reset values and active cell count. The bundled thresholds match the public C1 example and the observations are synthetic. The expected state at these settled samples is a specification check, not a battery or firmware simulation. The report does not exercise current, temperature, protection delays or a physical FET.

## Replay

```text
python -B c1_uv_replay.py demo.json
```

## Regression checks

```text
python -B -m unittest discover -s . -v
```

Requires Python 3.10 or newer and its standard library. Run from the repository root. Exit codes are 0 for accepted evidence, 1 for a reported issue, and 2 for invalid or incomplete input.
