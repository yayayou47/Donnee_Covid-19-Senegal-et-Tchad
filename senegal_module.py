#! /usr/bin/env python
# -*- coding: utf-8 -*-
#-------------------------------------------------
#-  (c) Yaya Youssouf  y.youssouf.47@gmail.com 
#  Created : 08/12/2021
#  Last update: 08/12/2021
#-------------------------------------------------
#-------------------------------------------------


import numpy as np
import pandas as pd
import datetime as dt
#import random as rd
import csv
import sys
from statistics import mean, median, stdev
from matplotlib.ticker import FuncFormatter

import covid_module as cm
fn =  cm.Fonction()
gb = cm.Global_Variable()

# Variables Locales Senegale

class Var_Senegal(object):
	def  __init__(self):
                # Mise à jour des données (2021)
                self.date = dt.datetime.now()
                df= pd.read_csv("Senegal_Covid_19_Time_Series_Data.csv")
                self.df   = df
                self.D_Debut = "2022/10/23"
                self.D_fin = "2022/11/3"
                self.Ech =   [635,608,284,426,367,413,336,575,428,209,463,138]
                self.Posi =  [17,8,17,12,9,4,10,15,8,3,6,4]
                self.Imp =   [2,1,6,0,1,1,0,2,0,1,1,0]
                self.Con =   [0,0,0,0,0,0,0,0,0,0,0,0]
                self.Com =   [15,7,11,12,8,3,10,13,8,2,5,4]
                self.Gue =   [13,14,10,8,12,14,10,7,10,14,7,9]
                self.Grave = [0,0,0,0,0,0,0,0,0,0,0,0]
                self.Dec =   [0,0,0,0,0,0,0,0,0,0,0,0]
                self.Vac=    [0,9302,14632,11873,5753,0,0,0,45365,7680,13167,8714]

                self.Long = len(df.index) ; print("Nb_Jours_Senegal = " , self.Long )
                self.jr = np.arange(self.Long)
                self.t_infty = self.jr[-1]
                self.Pop_Senegal = 16705608 # Estimation 2020
                self.invPs = 1/self.Pop_Senegal
                self.LV1_I = 0   # Left Vague_1 Index 
                self.RV1_I = 251 # Right Vague_1 Index 
                self.LV2_I = self.RV1_I # Left Vague_2 Index 
                self.RV2_I = 418	# Right Vague_2 Index 
                self.LV3_I = self.RV2_I  # Left Vague_3 Index 
                self.RV3_I = 622 # Right Vague_3 Index 
                self.LV4_I = self.RV3_I  # Left Vague_4 Index 
                self.RV4_I = self.t_infty # Right Vague_4 Index 
                self.delay_Removed  =0; self.Rec_Actif = -4 ; self.adj_Pos = 1 ; self.adj_Ech = -69; self.adj_inf = -8; self.Tui = 1; self.adj_vac = -2931 ; self.fac = 2.5 ; self.adj_gue = 11 ; self.adj_dec = 1
                self.Tau = 0.1 # Echelle Taux de positivité-guérison
                
                
                if (gb.Mode ==  'a') :
                        self.jour_label =  'Time (in days) from ' + "20/03/05" + ' to ' + fn.convert_english_date(self.D_fin) + ' (' +str(self.Long)+ " days"+ ')'
                        self.data_label =  'Data from ' + "20/03/05" + ' to ' + fn.convert_english_date(self.D_fin) + ' (' +str(self.Long)+ " days"+ ')'
                        self.Title_1 =  "Senegal-Covid-19 Outbreaks "; self.Title_3 = 'Senegal- Mean Cases per month'
                        self.Title_4 = " SIR Phases Space" 
                        self.Juin20_Pic_Date ="20/06/02"; self.Aout20_Pic_Date ="20/08/19" ; self.Nov20_min_Date = "20/11/11"
                        self.Fev21_Pic_Date ="21/02/21" ; self.Avril21_min_Date = "21/04/27" ;self.Aout21_Pic_Date = "21/08/08"
                        self.Nov21_min_Date = "21/11/20";self.Jan22_Pic_Date = "22/01/16" 
                        self.Juillet22_Pic_Date = "22/07/29"                 
                else:              
                        self.jour_label = 'Temps (jour) du ' +  "05/03/2020" +  ' au ' + fn.convert_french_date(self.D_fin) + ' (' +str(self.Long)+ " jours"+ ')'
                        self.data_label =  'Données du '+   "05/03/2020"+ ' au '  + fn.convert_french_date(self.D_fin) + ' (' +str(self.Long)+ " jours"+ ')'
                        self.Title_1 =  "Sénégal Evolution Covid-19 "; self.Title_3 = 'Sénégal- Moyenne  des Cas par moi '
                        self.Title_4 = " Espace des Phases SIR"
                        self.Juin20_Pic_Date ="02/06/20" ; self.Aout20_Pic_Date ="19/08/20" ; self.Nov20_min_Date = "11/11/20"
                        self.Fev21_Pic_Date ="21/02/21"; self.Avril21_min_Date = "27/04/21" ; self.Aout21_Pic_Date = "08/08/21"
                        self.Nov21_min_Date = "20/11/21";self.Jan22_Pic_Date = "16/01/22" 
                        self.Juillet22_Pic_Date = "29/07/22" 
                                
                self.Tl_Ech = df[ "Tl_Ech"] = df["Echantillons"].cumsum() ; self.Tl_Ech_N = df[ "Tl_Ech_N"] = fn.Nmz_Max(df[ "Tl_Ech"])
                self.Tl_Gue = df[ "Tl_Gue"] = df["Gueris"].cumsum() ; self.Tl_Gue_N = df[ "Tl_Gue_N"] = fn.Nmz_Max(df[ "Tl_Gue"])
                self.new_cas = df[ "Positifs"] + self.adj_Pos
                df.loc[90:104, "Positifs"] = df.loc[90:105,"Positifs"] +1
                self.new_cas_N = df["Positifs_N"] = fn.Nmz_Max(df[ "Positifs"])
                self.Tl_Cas_Pos = df[ "Tl_Cas_Pos"] = df["Positifs"].cumsum() ; self.Tl_Cas_Pos_N = df[ "Tl_Cas_Pos_N"] = fn.Nmz_Max(df[ "Tl_Cas_Pos"])
                self.Tl_Cas_Dec = df[ "Tl_Cas_Dec"] = df["Deces"].cumsum() ; self.Tl_Cas_Dec_N = df[ "Tl_Cas_Dec_N"] = fn.Nmz_Max(df[ "Tl_Cas_Dec"])
                self.Tl_Cas_Imp = df[ "Tl_Cas_Imp"] = df["Importes"].cumsum() ; self.Tl_Cas_Imp_N = df[ "Tl_Cas_Imp_N"] = fn.Nmz_Max(df[ "Tl_Cas_Imp"])
                self.Tl_Cas_Com = df[ "Tl_Cas_Com"] = df["Communautaire"].cumsum() ; self.Tl_Cas_Com_N = df[ "Tl_Ech_N"] = fn.Nmz_Max(df[ "Tl_Cas_Com"])
                self.Tl_Cas_Con = df[ "Tl_Cas_Con"] = df["Contacts"].cumsum() ; self.Tl_Cas_Con_N = df[ "Tl_Cas_Con_N"] = fn.Nmz_Max(df[ "Tl_Cas_Con"])
                self.Tl_vaccines = df[ "Tl_vaccines"] = df["Vaccines"].cumsum() ; self.Tl_vaccines_N = df[ "Tl_vaccines_N"] = fn.Nmz_Max(df[ "Tl_vaccines"])
                self.Tl_cas_grave = df[ "Tl_cas_grave"] = df["Graves"].cumsum() ; self.Tl_cas_grave_N = df[ "Tl_cas_grave_N"] = fn.Nmz_Max(df[ "Tl_cas_grave"])
                self.Removed = df[ "Removed"] = self.Tl_Gue + self.Tl_Cas_Dec  ; self.Removed_N = df[ "Removed_N"] = fn.Nmz_Max(df[ "Removed"])
                self.Actif = df[ "Actif"] =  self.Tl_Cas_Pos - self.Removed + self.Rec_Actif  ; self.Actif_N = df[ "Actif_N"] = fn.Nmz_Max(self.Actif)
                self.RsurI = self.Removed_N/self.Actif_N ; self.RsurI_N = fn.Nmz_Max(self.RsurI)
                ##########################
                df.to_csv('Data_Senegal'+ str(self.date.month) + str(self.date.year))	
                ##########################
                self.Max_Tl_Gue = np.max(self.Tl_Gue)
                self.Max_Tl_Pos = np.max(self.Tl_Cas_Pos)
                self.Max_Tl_Dec = np.max(self.Tl_Cas_Dec)
                self.Max_Tl_Com = np.max(self.Tl_Cas_Com)
                self.Max_Tl_Imp = np.max(self.Tl_Cas_Imp)
                self.Max_Tl_Con = np.max(self.Tl_Cas_Con)
                self.Max_Tl_vac = np.max(self.Tl_vaccines)
                self.Max_Tl_Grave = np.max(self.Tl_cas_grave)
                self.Max_Actif = np.max(self.Actif)
                self.Max_Tl_Ech = np.max(self.Tl_Ech)

                self.cas_grave_N = fn.Nmz_Max(df[ "Graves"])
                self.Gueris = df[ "Gueris"]
                self.Communautaire = df[ "Communautaire"]
                self.rem = df[ "Gueris"]+ df[ "Deces"]
                self.rem_N = fn.Nmz_Max(self.rem)
                self.inf = df[ "Positifs"] - self.rem
                self.susep = df[ "Echantillons"]/self.Max_Tl_Ech ; self.susep_N = fn.Nmz_Max(self.susep)

                self.Juin20_Pic = 1838 ; self.Juin20_PI = 89 
                self.Aout20_Pic = np.max(self.Actif[160:180]) ; self.Aout20_PI = np.argmax(self.Actif[160:180])+160
                self.Fev21_Pic = np.max(self.Actif[334:370]) ; self.Fev21_PI = np.argmax(self.Actif[334:370])+334 
                self.Nov20_min = np.min(self.Actif[234:276]) ; self.Nov20_MI  = np.argmin(self.Actif[234:276])+234 
                self.Avril21_min = np.min(self.Actif[400:476]) ; self.Avril21_MI  = np.argmin(self.Actif[400:476])+400 
                self.Aout21_Pic = np.max(self.Actif[520:530]) ; self.Aout21_PI = np.argmax(self.Actif[520:530])+520
                self.Nov21_min = np.min(self.Actif[590:650]) ; self.Nov21_MI  = np.argmin(self.Actif[590:650])+590
                self.Jan22_Pic = np.max(self.Actif[676:690]) ; self.Jan22_PI = np.argmax(self.Actif[676:690])+676 
                self.Juillet22_Pic = np.max(self.Actif[860:895]) ; self.Juillet22_PI = np.argmax(self.Actif[860:895])+860

                self.To_Ech = fn.To( self.Max_Tl_Ech,self.Pop_Senegal)
                self.To_Pos = fn.To(self.Max_Tl_Pos+self.adj_Pos , self.Max_Tl_Ech+self.adj_Ech) 
                self.Vec_To_Pos_N = self.fac*self.Tl_Cas_Pos_N /self.Tl_Ech_N
                self.To_Gue = fn.To(self.Max_Tl_Gue, self.Max_Tl_Pos+self.adj_Pos)
                self.Vec_To_Gue_N = self.fac*self.Tl_Gue_N /self.Tl_Cas_Pos_N 
                self.To_Actif = fn.To(df.loc[df.index.stop-1,"Actif"], self.Max_Tl_Pos+self.adj_Pos)
                self.To_Dec = fn.To(self.Max_Tl_Dec, self.Max_Tl_Pos+self.adj_Pos )
                self.To_Con = fn.To(self.Max_Tl_Con, self.Max_Tl_Pos+self.adj_Pos )
                self.To_Com = fn.To(self.Max_Tl_Com, self.Max_Tl_Pos+self.adj_Pos )
                self.To_Imp = fn.To(self.Max_Tl_Imp, self.Max_Tl_Pos+self.adj_Pos ) 
                self.To_Vac = fn.To(self.Max_Tl_vac+self.adj_vac, self.Pop_Senegal )
