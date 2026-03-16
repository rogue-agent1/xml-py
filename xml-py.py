#!/usr/bin/env python3
"""XML parser and query tool."""
import xml.etree.ElementTree as ET,argparse,json
def elem_to_dict(elem):
    d={"tag":elem.tag}
    if elem.attrib: d["attrs"]=elem.attrib
    if elem.text and elem.text.strip(): d["text"]=elem.text.strip()
    children=[elem_to_dict(c) for c in elem]
    if children: d["children"]=children
    return d
def main():
    p=argparse.ArgumentParser();p.add_argument("file")
    sub=p.add_subparsers(dest="cmd")
    sub.add_parser("to-json");a=sub.add_parser("find");a.add_argument("xpath")
    a=sub.add_parser("attrs");a.add_argument("xpath")
    sub.add_parser("tags")
    args=p.parse_args();tree=ET.parse(args.file)
    if args.cmd=="to-json": print(json.dumps(elem_to_dict(tree.getroot()),indent=2))
    elif args.cmd=="find":
        for e in tree.findall(args.xpath): print(ET.tostring(e,encoding="unicode"))
    elif args.cmd=="attrs":
        for e in tree.findall(args.xpath): print(e.attrib)
    elif args.cmd=="tags":
        tags=set()
        for e in tree.iter(): tags.add(e.tag)
        for t in sorted(tags): print(t)
if __name__=="__main__": main()
