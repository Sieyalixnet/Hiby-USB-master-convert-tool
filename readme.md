# Introduction

## brief

An easy `Hiby USB master` Equalizer bands/gains convert tool basing on <https://autoeq.app/> output file. If you use `Hiby FC5` DAC etc., you can use this tool to convert the bands/gains easily.

## How to use

0. run `python -m pip install ./requirements.txt`
1. GO TO <https://autoeq.app/>, find your target EQ
2. select `EqualizerAPO ParametricEq` on the right of the page (recommended) and download the file. Open the downloaded file and copy the text into `bands_gains.txt` in this dir (or you can replace it). You can also select `10-band Graphic Eq` and copy the 10 bands into `bands_gains.txt` in this dir.
3. fill the neccessary information in `config.yaml`
4. run `python main.py` in powershell or command line tool.


FOR `bands_gains.txt`, it only support two kinds of bands details text:

`10-band Graphic Eq`

```text
Frequency (Hz)	Gain (dB)
31	3.8
63	0.8
125	-0.4
250	-1.4
500	-1.7
1000	-1.6
2000	5.1
4000	-1.9
8000	0.4
16000	7.5
```

OR

`EqualizerAPO ParametricEq`

```text
Preamp: -4.61 dB
Filter 1: ON LSC Fc 105.0 Hz Gain 3.7 dB Q 0.70
Filter 2: ON PK Fc 94.5 Hz Gain -1.8 dB Q 0.44
Filter 3: ON PK Fc 498.4 Hz Gain -2.5 dB Q 1.21
Filter 4: ON PK Fc 628.4 Hz Gain 1.0 dB Q 2.28
Filter 5: ON PK Fc 947.3 Hz Gain -2.0 dB Q 2.89
Filter 6: ON PK Fc 1976.6 Hz Gain 4.4 dB Q 1.37
Filter 7: ON PK Fc 3744.3 Hz Gain -1.7 dB Q 6.00
Filter 8: ON PK Fc 4814.0 Hz Gain -2.1 dB Q 4.88
Filter 9: ON PK Fc 6205.6 Hz Gain -1.6 dB Q 6.00
Filter 10: ON HSC Fc 10000.0 Hz Gain 4.8 dB Q 0.70
```

## parameters

you can use `python main.py --help` the know which parameters can be specified.