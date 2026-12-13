# -*- coding: utf-8 -*-
"""康熙字典 三十六卷数据（自四庫底本解析）。"""
import os, json
DATA = json.load(open(os.path.join(os.path.dirname(__file__), "data.json"), encoding="utf-8"))
