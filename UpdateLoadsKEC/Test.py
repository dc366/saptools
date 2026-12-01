# -*- coding: utf-8 -*-
"""
Created on Tues Dec 1 2026

@author: ACP
"""

import attach
sapBox = attach.sapApplication()
from tqdm import tqdm
import pandas as pd

jtLabel = "Op-Flr_1912"
LoadPat = "testPat"
Value = [1, 2, 3, 4, 5, 6]
Replace = True
CSys = "Global"
ItemType = 0


#sapBox.SapModel.PointObj.SetLoadForce(jtLabel, LoadPat, Value, Replace, CSys, ItemType)


# Read Excel file and create dictionary
df = pd.read_excel('Mapper.xlsx', sheet_name='PointMap')
point_mapping = dict(zip(df['SAP Point'], df['Arup Point']))

# Usage:
arup_name = point_mapping['Op-Flr_793']  # Returns corresponding Arup Point
print(arup_name)


#Update Superstructure CDL

