#! /usr/bin/env python
# -*- coding: utf-8 -*-
#-------------------------------------------------
#-  (c) Yaya Youssouf  y.youssouf.47@gmail.com 
#  Created : 08/12/2021
#  Last update: 08/12/2021
#-------------------------------------------------
#-------------------------------------------------

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import datetime as dt
import random as rd
import csv
import sys
from statistics import mean, median, stdev
from matplotlib.ticker import FuncFormatter

import covid_module as cm
fn =  cm.Fonction()
gb = cm.Global_Variable()
date_format = "%Y/%m/%d"

# Variables Locales Tchad
class Var_Tchad(object):
	def  __init__(self):
		# Mise à jour des données (2021)
                global date_format
		#Module(self):
                self.date = dt.datetime.now()
                df= pd.read_csv("Tchad_Covid_19_Time_Series_Data.csv")
                df1= pd.read_excel("Tchad_Month_Per_Month.xlsx")
                self.df1 = df1
                self.df   = df
                self.D_Debut = "2021/10/11"
                self.D_finFixe = "2021/10/15"
                self.D_fin = "2022/10/23"
                
                a = pd.to_datetime("2020/03/19" , format=date_format)
                b = pd.to_datetime(self.D_fin , format=date_format)
                delta = (b-a)
                self.LongDyn = int (delta.days/30)
                print(self.LongDyn)
               
                self.Ech =   [202,291,287,270,228]
                self.Posi =   [0,2,2,0,4]
                self.Gue =   [1,7,0,1,0]
                self.Dec =   [0,0,0,0,0]
		
                self.Long = len(df.index) ; print("Nb_Jours_Tchad = " , self.Long )
                 
                self.jr = np.arange(self.Long)
                self.t_infty = self.jr[-1]
                self.Pop_Tchad = 15.95*10**6 # Estimation 2020
                self.invPt = 1/self.Pop_Tchad
                self.LV1_I = 0   # Left Vague_1 Index 
                self.RV1_I = 125 # Right Vague_1 Index 
                self.LV2_I = self.RV1_I # Left Vague_2 Index 
                self.RV2_I = 268	# Right Vague_2 Index 
                self.LV3_I = self.RV2_I  # Left Vague_3 Index
                self.RV3_I = self.t_infty # Right Vague_3 Index

                self.tau = 0.1 # Echelle pour le self.Tau de positivité et de guérison
                self.delay_Removed  =0  ; self.Rec_Actif = 0 # Special_added on DataFrame Moov
                self.adj_Ech  = 0 ; self.adj_Pos = 5; self.adj_inf = 3; self.adj_Gue = 0; self.adj_Dec = 5; self.fac = 2.5
                self.adj_Pos_M = -5; self.adj_inf_M = 0; self.adj_Gue_M = 0; self.adj_Dec_M = 5
               
                
                if (gb.Mode ==  'a') :
                        self.jour_label =  'Time (in days) from ' + "20/03/19" + ' to ' + fn.convert_english_date(self.D_finFixe) + ' (' +str(self.Long)+ " days"+ ')'
                        self.month_label =  'Time (in month) from ' + "20/03/19" + ' to ' + fn.convert_english_date(self.D_fin) + ' (' +str(self.LongDyn)+ " months"+ ')'
                        self.data_label =  'Data from ' + "20/03/19" + ' to ' + fn.convert_english_date(self.D_fin) + ' (' +str(self.Long)+ " days"+ ')'
                        self.Title_1 =  "Chad-Covid-19 Outbreaks"; self.Title_3 = 'Chad- Mean Cases per month'
                        self.Title_Monthly =  "Chad-Covid-19 Monthly Outbreaks"
                        self.Title_4 = " SIR Phases Space"
                        self.Mai20_Pic_Date ="20/05/24"; self.Juillet20_Min_Date = " 20/07/12"; self.Oct20_Pic_Date ="20/10/15"
                        self.Decembre20_Min_Date = " 20/12/12"; self.Jan21_Pic_Date ="21/01/29"; self.Juin21_Min_Date = " 21/06/13"
                else:
                        self.jour_label = 'Temps (jour) du ' + "19/03/20" + ' au ' + fn.convert_french_date(self.D_finFixe) + ' (' +str(self.Long)+ " jours"+ ')'
                        self.month_label = 'Temps (Moi) du ' + "19/03/20" + ' au ' + fn.convert_french_date(self.D_fin) + ' (' +str(self.LongDyn)+ " mois"+ ')'
                        self.data_label =  'Donnée du ' + "19/03/20" + ' au ' + fn.convert_french_date( self.D_fin) + ' (' +str(self.Long)+ " jours"+ ')'
                        self.Title_1 =  "Tchad-Evolution Covid-19 "; self.Title_3 = 'Tchad-Moyenne des Cas par moi '
                        self.Title_Monthly =  "Tchad-Evolution Mensuelle Covid-19 "
                        self.Title_4 = " Espace des Phases SIR"
                        self.Mai20_Pic_Date ="24/05/20"; self.Juillet20_Min_Date = " 12/07/20"; self.Oct20_Pic_Date ="15/10/20"
                        self.Decembre20_Min_Date = " 12/12/20" ; self.Jan21_Pic_Date ="29/01/21" ; self.Juin21_Min_Date = " 13/06/21"
                        
                self.Tl_Ech = df[ "Tl_Ech"] = df["Echantillons"].cumsum() ; self.Tl_Ech_N = df[ "Tl_Ech_N"] = fn.Nmz_Max(df[ "Tl_Ech"])
                self.Tl_Gue = df[ "Tl_Gue"] = df["Gueris"].cumsum() ; self.Tl_Gue_N = df[ "Tl_Gue_N"] = fn.Nmz_Max(df[ "Tl_Gue"])
                self.Tl_Cas_Pos = df[ "Tl_Cas_Pos"] = df["Positifs"].cumsum() ; self.Tl_Cas_Pos_N = df[ "Tl_Cas_Pos_N"] = fn.Nmz_Max(df[ "Tl_Cas_Pos"])
                self.Tl_Cas_Dec = df[ "Tl_Cas_Dec"] = df["Deces"].cumsum() ; self.Tl_Cas_Dec_N = df[ "Tl_Cas_Dec_N"] = fn.Nmz_Max(df[ "Tl_Cas_Dec"])
                self.Removed = df[ "Removed"] = self.Tl_Gue + self.Tl_Cas_Dec  ; self.Removed_N = df[ "Removed_N"] = fn.Nmz_Max(df[ "Removed"])
                self.Actif = df[ "Actif"] =  self.Tl_Cas_Pos - self.Removed + self.Rec_Actif  ;
                self.Actif_N =df[ "Actif_N"]= fn.Nmz_Max(self.Actif)
                self.RsurI = self.Removed_N/self.Actif_N ; self.RsurI_N = fn.Nmz_Max(self.RsurI)
                
                self.month_tchad = df1["Moi"]
                self.month_number_vector = df1["Num"]
                self.Tl_Ech_M = df1[ "Tl_Ech"] = df1["Echantillons"].cumsum() 
                self.Tl_Ech_MN = df1[ "Tl_Ech_N"] = fn.Nmz_Max(df1[ "Tl_Ech"])
                self.new_cas_M = df1["Positifs"]
                self.new_cas_MN =  fn.Nmz_Max(self.new_cas_M)
                self.Tl_Cas_Pos_M = df1[ "Tl_Cas_Pos"] = df1["Positifs"].cumsum() 
                self.Tl_Cas_Pos_MN = df1[ "Tl_Cas_Pos_N"] = fn.Nmz_Max(df1[ "Tl_Cas_Pos"])
                self.Actif_M = df1[ "Actif"] 
                self.Tl_Actif_M  =df1[  "Tl_Actif"] =self.Actif_M.cumsum()
                self.Actif_MN =df1[ "Actif_N"]= fn.Nmz_Max(self.Actif_M)
                self.Removed_M = df1[ "Removed"] = self.Tl_Cas_Pos_M - self.Tl_Actif_M   
                self.Removed_MN = df1[ "Removed_N"] = fn.Nmz_Max(df1[ "Removed"])
                self.Dec_M = df1["Deces"] 
                self.Dec_MN = df1[ "Deces_N"] = fn.Nmz_Max(df1[ "Deces"])
                self.Tl_Cas_Dec_M = df1[ "Tl_Cas_Dec"] = df1["Deces"].cumsum()
                self.Tl_Cas_Dec_MN = df1[ "Tl_Cas_Dec_N"]= fn.Nmz_Max(df1[ "Tl_Cas_Dec"])
                #self.Tl_Gue_M = df1["Tl_Gueris"]= 
                #self.Gue_MN = fn.Nmz_Max(self.Gue_M)
                #self.Tl_Gue_MN = df1[ "Tl_Gue_N"] = fn.Nmz_Max(self.Tl_Gue_M )
                
                
                ##########################
                df1.to_csv('Data_Tchad_PerMonth'+ str(self.date.month) + str(self.date.year))
                df.to_csv('Data_Tchad'+ str(self.date.month) + str(self.date.year))	
                ##########################

                self.Max_Tl_Gue = np.max(self.Tl_Gue)
                self.Max_Tl_Pos = np.max(self.Tl_Cas_Pos)
                self.Max_Tl_Dec = np.max(self.Tl_Cas_Dec)
                self.Max_Actif = np.max(self.Actif)
                self.Max_Tl_Ech = np.max(self.Tl_Ech)
                self.Max_Tl_Cas_Pos = np.max(self.Tl_Cas_Pos)
                
                
                self.Max_Tl_Pos_M = np.max(self.Tl_Cas_Pos_M)
                self.Max_Tl_Dec_M = np.max(self.Tl_Cas_Dec_M)
                self.Max_Actif_M = np.max(self.Actif_M)
                self.Max_Tl_Ech_M = np.max(self.Tl_Ech_M)
                self.Max_Tl_Cas_Pos_M = np.max(self.Tl_Cas_Pos_M)
                self.Max_Tl_Gue_M = self.Max_Tl_Pos_M+self.adj_Pos_M - df1.loc[df1.index.stop-1,"Actif"]- self.Max_Tl_Dec_M -self.adj_Dec_M

                self.new_cas = df[ "Positifs"] ; self.new_cas_N = df[ "Positifs_N"]= fn.Nmz_Max(df[ "Positifs"]) 
                self.Gueris = df[ "Gueris"]
                self.rem = df[ "Gueris"]+ df[ "Deces"]
                self.rem_N = fn.Nmz_Max(self.rem)
                self.inf = df[ "Positifs"] - self.rem
                self.susep = df[ "Echantillons"]/self.Max_Tl_Ech ; self.susep_N = fn.Nmz_Max(self.susep)

                self.Mai20_Pic = np.max(self.Actif[60:75]) ; self.Mai20_PI = np.argmax(self.Actif[60:75])+60
                self.Juillet20_Min = self.Actif[125]; self.Juillet20_MI = 125
                self.Oct20_Pic = np.max(self.Actif[203:254]); self.Oct20_PI = np.argmax(self.Actif[203:254])+203 
                self.Decembre20_Min = self.Actif[268]; self.Decembre20_MI = 268 
                self.Jan21_Pic = np.max(self.Actif[300:]); self.Jan21_PI = np.argmax(self.Actif[300:])+300
                self.Juin21_Min = self.Actif[450] ; self.Juin21_MI = 450

                self.To_Ech = fn.To( self.Max_Tl_Ech,self.Pop_Tchad)
                self.To_Pos = fn.To(self.Max_Tl_Pos+self.adj_Pos , self.Max_Tl_Ech+self.adj_Ech) 
                self.Vec_To_Pos_N = self.fac*self.Tl_Cas_Pos_N /self.Tl_Ech_N
                self.To_Gue = fn.To(self.Max_Tl_Gue+ self.adj_Gue, self.Max_Tl_Pos+self.adj_Pos)
                self.Vec_To_Gue_N = self.fac*self.Tl_Gue_N /self.Tl_Cas_Pos_N 
                self.To_Actif = fn.To(df.loc[df.index.stop-1,"Actif"], self.Max_Tl_Pos+self.adj_Pos)
                self.To_Dec = fn.To(self.Max_Tl_Dec, self.Max_Tl_Pos+self.adj_Pos )
                
                self.To_Ech_M = fn.To( self.Max_Tl_Ech_M,self.Pop_Tchad)
                self.To_Pos_M = fn.To(self.Max_Tl_Pos_M+self.adj_Pos_M , self.Max_Tl_Ech_M+self.adj_Ech) 
                self.To_Gue_M = fn.To(self.Max_Tl_Gue_M+ self.adj_Gue_M, self.Max_Tl_Pos_M+self.adj_Pos_M)
                self.To_Actif_M = fn.To(df1.loc[df1.index.stop-1,"Actif"], self.Max_Tl_Pos_M+self.adj_Pos_M)
                self.To_Dec_M = fn.To(self.Max_Tl_Dec_M+self.adj_Dec_M, self.Max_Tl_Pos_M+self.adj_Pos_M )
                
                
