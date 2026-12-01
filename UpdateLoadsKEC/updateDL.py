# -*- coding: utf-8 -*-
"""
Created on Tues Dec 1 2026

@author: ACP
"""
import attach
sapBox = attach.sapApplication()
from tqdm import tqdm
import pandas as pd

# jtLabel = "Op-Flr_1912"
# LoadPat = "testPat"
# Value = [1, 2, 3, 4, 5, 6]
Replace = True
CSys = "Global"
ItemType = 0

#sapBox.SapModel.PointObj.SetLoadForce(jtLabel, LoadPat, Value, Replace, CSys, ItemType)

def create_mapping_dict(excel_file, sheet_name, key_column, value_column, header_row=8):
    df = pd.read_excel(excel_file, sheet_name=sheet_name, header=header_row)
    return dict(zip(df[key_column], df[value_column]))

# Usage - with default header_row=8
#point_mapping = create_mapping_dict('Mapper.xlsx', 'PointMap', 'SAP Point', 'Arup Point')
# Or specify different header row if needed
#material_mapping = create_mapping_dict('Mapper.xlsx', 'MaterialMap', 'SAP Material', 'Arup Material', header_row=5)

CDLPat = "1b CDL Superstr"
SDLPat = "2b SDL Superstr"
rxnFile = '20261106 - MainBld and EastAnn Column Reactions.xlsx'
point_mapping = create_mapping_dict('Mapper.xlsx', 'PointMap', 'SAP Point', 'Arup Point', header_row = 0)
selfWeightDict = create_mapping_dict(rxnFile, 'Reaction Summary', 'NODE', 'Self Weight', header_row = 8)
SDLDict = create_mapping_dict(rxnFile, 'Reaction Summary', 'NODE', 'SDL', header_row = 8)
FacadeDict = create_mapping_dict(rxnFile, 'Reaction Summary', 'NODE', 'Façade', header_row = 8)

for sap_point, arup_point in point_mapping.items():
    print(f"SAP: {sap_point} -> Arup: {arup_point}")
    CDLValue = [0, 0, -1* selfWeightDict[arup_point], 0, 0, 0]
    SDLValue = [0, 0, -1* (SDLDict[arup_point] + FacadeDict[arup_point]), 0, 0, 0]
    print(CDLValue[2])
    print(SDLValue[2])
    sapBox.SapModel.PointObj.SetLoadForce(sap_point, CDLPat, CDLValue, Replace, CSys, ItemType)
    sapBox.SapModel.PointObj.SetLoadForce(sap_point, SDLPat, SDLValue, Replace, CSys, ItemType)
