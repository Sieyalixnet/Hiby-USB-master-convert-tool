import argparse
import json
from typing import List
import yaml
import re

PARAMETRIC_EQ_REGEX =  "Filter ([0-9]*): ([A-Z]*) ([A-Z]*) Fc ([0-9]\d*\.?\d*) Hz Gain (-?[0-9]\d*\.?\d*) dB Q ([0-9]\d*\.?\d*)"

def process_10_bands_EQ(base,config,eq:List[str]):
    new_bands = []
    for i in range(0, len(eq)):
        freq_base = base["bands"][0].copy()
        row = eq[i]
        key_value = row.split("\t")
        
        try:
            if key_value[0].startswith("Frequency"):
                continue
            freq_base["freq"] = int(round(float(key_value[0])))
            freq_base["gain"] = float(key_value[1])
            freq_base["q"] = config['q']
            freq_base["filter"] = config['filter']
            new_bands.append(freq_base)
            print("got new band:", freq_base)
        except Exception as e:
            print(e)
            continue
    return new_bands

def process_EqualizerAPO_ParametricEq(base,eq_raw:str):
    new_bands=[]
    groups = re.findall(PARAMETRIC_EQ_REGEX, eq_raw)
    for i in range(0, len(groups)):
        freq_base = base["bands"][0].copy()
        key_value = groups[i]
        try:
            freq_base["freq"] = round(float(key_value[3]))
            freq_base["gain"] = float(key_value[4])
            freq_base["q"] = float(key_value[5])
            if key_value[2]=="PK":
                freq_base["filter"] = 1
            elif key_value[2]=="LSC":
                freq_base["filter"] = 0
            elif key_value[2]=="HSC":
                freq_base["filter"] = 2
            print("got new band:", freq_base)
            new_bands.append(freq_base)
        except Exception as e:
            print(e)
            continue
    return new_bands

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--file', type=str, default="config.yaml", help="config file read")
    parser.add_argument('--output', type=str,default=None,  help="temporary output file name. DONT ADD SUFFIX. if it is None, it will use the name in config ")
    parser.add_argument('--preamp', type=float,default=None,  help="temporary pre amp. if it is None, it will use the name in config.yaml or bands_gains.txt (according to the type of eq) ")
    parser.add_argument('--bands', type=str,default="./bands_gains.txt",  help="the bands file. it support 2 kinds of text file please read README.md")
    opt = parser.parse_args()
    with open("./base", "rt",encoding="utf-8") as f:
        base = json.load(f)
    with open(opt.file, "rt",encoding="utf-8") as f:
        config = yaml.safe_load(f)
    with open(opt.bands, "rt",encoding="utf-8") as f:
        eq_raw = f.read() 
    # loads bands gains details and apply them
    new_bands = []
    eq = eq_raw.split("\n")
    if eq_raw.startswith("Preamp:"):
        base["pre_amp"] = float(eq[0].split(" ")[1])
        new_bands = process_EqualizerAPO_ParametricEq(base,eq_raw)
    else:
        base["pre_amp"] = config["pre_amp"]
        new_bands = process_10_bands_EQ(base,config,eq)
    base["bands"] = new_bands
    
    #setting output config
    base["name"] = config["name"]
    base["device"] = config["device"]
    base["description"] = config["description"]
    if opt.preamp is not None:
        base["pre_amp"] = opt.preamp
    print("setting pre amp to",base["pre_amp"])
    if opt.output is not None:
        config["new_filename"] = opt.output
    with open(f"./{config['new_filename']}.peq", "wt",encoding="utf-8") as f:
        json.dump(base, f, indent=4)
    print(f"saved to {config['new_filename']}.peq")