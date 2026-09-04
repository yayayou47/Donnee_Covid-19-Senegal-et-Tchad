#! /usr/bin/env python
# -*- coding: utf-8 -*-
#-------------------------------------------------
#-  (c) Yaya Youssouf  y.youssouf.47@gmail.com 
#  Created : 1/04/2020
#  Last update: 14/04/2021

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
Mode= input("""Appuer 'f' pour FRANCAIS et 'a' pour l'AANGLAIS \n """)


class Fonction(object):
	def Nmz_Max(self, x):
		"""Normalize a vector"""
		self.x = x
		y = self.x/np.max(self.x)
		return y
	def To(self, x, y):
		self.x = x ; self.y = y
		To = self.x*100/self.y
		To = round(To,2)
		return To
	def Create_Data_Tchad_Csv (self, D_Debut,D_fin, Ech, Posi, Gue, Dec):
                [self.D_Debut,self.D_fin, self.Ech, self.Posi,  self.Gue, self.Dec ] = [D_Debut,D_fin, Ech, Posi, Gue, Dec]
                dates_20_21 = pd.date_range(self.D_Debut,self.D_fin)
                Data = {"Date":dates_20_21 , "Echantillons" : Ech , "Positifs": Posi, "Gueris": Gue , "Deces": Dec }
                df1 = df = pd.DataFrame(Data)
                df1.to_csv("Tchad_Covid_19_Time_Series_Data.csv")
                return df1.head()

	def Update_Data_Tchad_Csv(self, D_Debut,D_fin, Ech, Posi, Gue, Dec ):
		""" D_Debut et D_fin format '20200305' """
		[self.D_Debut,self.D_fin, self.Ech, self.Posi,  self.Gue, self.Dec ] = [D_Debut,D_fin, Ech, Posi, Gue, Dec]
		self.date_plage = pd.date_range(self.D_Debut, self.D_fin )
		nd = len(self.date_plage) ; print(nd)
		df  = pd.read_csv("Tchad_Covid_19_Time_Series_Data.csv", header=None)
		Data = {"Date": self.date_plage ,"Echantillons" : self.Ech , "Positifs": self.Posi ,"Gueris": self.Gue , "Deces": self.Dec}	
	
		if (nd == 1 ):
			Ind = [df.index.stop-1]
			print( 'index.stop = ',df.index.stop, 'index.start = ',df.index.start) 	
		else:
			Ind = pd.RangeIndex(start= df.index.stop+1, stop= df.index.stop+nd+1 , step=1)-2
			
		df1 = pd.DataFrame(Data, index = Ind)
		df1.to_csv("Tchad_Covid_19_Time_Series_Data.csv", mode='a', header=False)
		return None
	def per_Month(self, df, Var = 'Actif' ):

                df['Date']=pd.to_datetime(df['Date']) # Pour mettre les dates au format date time
                Jan = df['Date'].dt.month==1    # Pour extraire les ligne contenat janvier
                Fev = df['Date'].dt.month==2
                Mars = df['Date'].dt.month==3
                Avril = df['Date'].dt.month==4
                Mai = df['Date'].dt.month==5
                Juin = df['Date'].dt.month==6
                Juillet = df['Date'].dt.month==7
                Aout = df['Date'].dt.month==8
                Sept = df['Date'].dt.month==9
                Oct = df['Date'].dt.month==10
                Nov = df['Date'].dt.month==11
                Dec = df['Date'].dt.month==12

                
                Ma_Jan, Stda_Jan = df.loc[Jan,Var].mean() , df.loc[Jan,Var].std()  # Moyenne des actifs en Janvie
                Ma_Fev, Stda_Fev = df.loc[Fev,Var].mean() , df.loc[Fev,Var].std()
                Ma_Mars, Stda_Mars = df.loc[Mars,Var].mean() , df.loc[Mars,Var].std()
                Ma_Avril, Stda_Avril = df.loc[Avril,Var].mean() , df.loc[Avril,Var].std()  
                Ma_Mai, Stda_Mai = df.loc[Mai,Var].mean() , df.loc[Mai,Var].std()
                Ma_Juin, Stda_Juin = df.loc[Juin,Var].mean() , df.loc[Juin,Var].std()
                Ma_Juillet, Stda_Juillet = df.loc[Juillet,Var].mean() , df.loc[Juillet,Var].std()  
                Ma_Aout, Stda_Aout = df.loc[Aout,Var].mean() , df.loc[Aout,Var].std()
                Ma_Sept, Stda_Sept = df.loc[Sept,Var].mean() , df.loc[Sept,Var].std()
                Ma_Oct, Stda_Oct = df.loc[Oct,Var].mean() , df.loc[Oct,Var].std()  
                Ma_Nov, Stda_Nov = df.loc[Nov,Var].mean() , df.loc[Nov,Var].std()
                Ma_Dec, Stda_Dec = df.loc[Dec,Var].mean() , df.loc[Dec,Var].std()


                
                Moy_per_Moi = [Ma_Jan, Ma_Fev, Ma_Mars, Ma_Avril, Ma_Mai, Ma_Juin, Ma_Juillet, Ma_Aout, Ma_Sept, Ma_Oct, Ma_Nov, Ma_Dec ]
                Std_per_Moi = [Stda_Jan, Stda_Fev, Stda_Mars, Stda_Avril, Stda_Mai, Stda_Juin, Stda_Juillet, Stda_Aout, Stda_Sept,
                                     Stda_Oct, Stda_Nov, Stda_Dec ]



                return Moy_per_Moi , Std_per_Moi
 
class Global_Variable(object):
	def __init__(self):
		self.Fond_Color = 'lightyellow'
		self.Moi_encours = 'Septembre'
		self.Ech_Color = 'blue'
		self.Posi_Color = 'DarkOrange'  
		self.Gue_Color = 'DarkGreen' 
		self.Actif_Color = 'Red'
		self.Dec_Color = 'Magenta'
		self.date = dt.datetime.now()
		self.Moi = ['Jan','Fev', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Sept', 'Oct', 'Nov', 'Dec']

# Variables Locales Tchad
class Var_Tchad(object):
	def  __init__(self):
		# Mise à jour des données (2021)

		#Module(self):
                df= pd.read_csv("Tchad_Covid_19_Time_Series_Data.csv")
                self.df   = df
                self.D_Debut = "20210922"
                self.D_fin = "20210930"
                self.Ech =   [232,324,314,292,99,359,319,246,396]
                self.Posi =   [1,1,0,0,1,2,2,1,1]
                self.Gue =   [3,1,3,2,0,3,1,2,0]
                self.Dec =   [0,0,0,0,0,0,0,0,0] 
                
		
                self.Long = len(df.index) ; print("Long= " , self.Long )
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
                self.delay_Removed  =0  
                self.Rec_Actif = 0 # Special_added on DataFrame Moov
                self.adj_Ech  = 0
                self.adj_Pos = 10  
                self.adj_inf = -1
                self.adj_Gue = 0
                self.adj_Dec = 5
                self.fac = 1.02
                self.fac = 2.5

                self.Tl_Ech = df[ "Tl_Ech"] = df["Echantillons"].cumsum() ; self.Tl_Ech_N = df[ "Tl_Ech_N"] = fn.Nmz_Max(df[ "Tl_Ech"])
                self.Tl_Gue = df[ "Tl_Gue"] = df["Gueris"].cumsum() ; self.Tl_Gue_N = df[ "Tl_Gue_N"] = fn.Nmz_Max(df[ "Tl_Gue"])
                self.Tl_Cas_Pos = df[ "Tl_Cas_Pos"] = df["Positifs"].cumsum() ; self.Tl_Cas_Pos_N = df[ "Tl_Cas_Pos_N"] = fn.Nmz_Max(df[ "Tl_Cas_Pos"])
                self.Tl_Cas_Dec = df[ "Tl_Cas_Dec"] = df["Deces"].cumsum() ; self.Tl_Cas_Dec_N = df[ "Tl_Cas_Dec_N"] = fn.Nmz_Max(df[ "Tl_Cas_Dec"])
                self.Removed = df[ "Removed"] = self.Tl_Gue + self.Tl_Cas_Dec  ; self.Removed_N = df[ "Removed_N"] = fn.Nmz_Max(df[ "Removed"])
                self.Actif = df[ "Actif"] =  self.Tl_Cas_Pos - self.Removed + self.Rec_Actif  ;
                self.Actif_N =df[ "Actif_N"]= fn.Nmz_Max(self.Actif)
                self.RsurI = self.Removed_N/self.Actif_N ; self.RsurI_N = fn.Nmz_Max(self.RsurI)
                df.to_csv('Data_Tchad')

                self.Max_Tl_Gue = np.max(self.Tl_Gue)
                self.Max_Tl_Pos = np.max(self.Tl_Cas_Pos)
                self.Max_Tl_Dec = np.max(self.Tl_Cas_Dec)
                self.Max_Actif = np.max(self.Actif)
                self.Max_Tl_Ech = np.max(self.Tl_Ech)
                self.Max_Tl_Cas_Pos = np.max(self.Tl_Cas_Pos)


                self.new_cas = df[ "Positifs"] ; self.new_cas_N = df[ "Positifs_N"]= fn.Nmz_Max(df[ "Positifs"]) 
                self.Gueris = df[ "Gueris"]
                self.rem = df[ "Gueris"]+ df[ "Deces"]
                self.rem_N = fn.Nmz_Max(self.rem)
                self.inf = df[ "Positifs"] - self.rem
                self.susep = df[ "Echantillons"]/self.Max_Tl_Ech ; self.susep_N = fn.Nmz_Max(self.susep)

                self.Mai20_Pic = np.max(self.Actif[60:75]) ; self.Mai20_PI = np.argmax(self.Actif[60:75])+60; self.Mai20_Pic_Date ="24/05/20"
                self.Juillet20_Min = self.Actif[125]; self.Juillet20_MI = 125; self.Juillet20_Min_Date = " 12/07/20"
                self.Oct20_Pic = np.max(self.Actif[203:254]); self.Oct20_PI = np.argmax(self.Actif[203:254])+203 ; self.Oct20_Pic_Date ="15/10/20"
                self.Decembre20_Min = self.Actif[268]; self.Decembre20_MI = 268; self.Decembre20_Min_Date = " 12/12/20" 
                self.Jan21_Pic = np.max(self.Actif[300:]); self.Jan21_PI = np.argmax(self.Actif[300:])+300; self.Jan21_Pic_Date ="29/01/21"
                self.Juin21_Min = self.Actif[450] ; self.Juin21_MI = 450; self.Juin21_Min_Date = " 13/06/21"

                self.To_Ech = fn.To( self.Max_Tl_Ech,self.Pop_Tchad)
                self.To_Pos = fn.To(self.Max_Tl_Pos+self.adj_Pos , self.Max_Tl_Ech+self.adj_Ech) 
                self.Vec_To_Pos_N = self.fac*self.Tl_Cas_Pos_N /self.Tl_Ech_N
                self.To_Gue = fn.To(self.Max_Tl_Gue+ self.adj_Gue, self.Max_Tl_Pos+self.adj_Pos)
                self.Vec_To_Gue_N = self.fac*self.Tl_Gue_N /self.Tl_Cas_Pos_N 
                self.To_Actif = fn.To(df.loc[df.index.stop-1,"Actif"], self.Max_Tl_Pos+self.adj_Pos)
                self.To_Dec = fn.To(self.Max_Tl_Dec, self.Max_Tl_Pos+self.adj_Pos )
		

                
plt.close('all')

time_2pi = np.linspace(0, 2*np.pi, 100)
sinus_abs = np.abs( np.sin(time_2pi))


gb =  Global_Variable()
fn =  Fonction()
td = Var_Tchad()


def Update():
	fn.Update_Data_Tchad_Csv(td.D_Debut,td.D_fin, td.Ech, td.Posi,td.Gue, td.Dec)
	return None

# Lod data
df = td.df

		
def  plot_Per_Month_Tchad( ):
        Moy_per_Moi , Std_per_Moi = fn.per_Month(df, Var=  "Actif_N")
        P_Moy_per_Moi , P_Std_per_Moi = fn.per_Month(df,Var='Positifs_N' )
        Rem_Moy_per_Moi , Rem_Std_per_Moi = fn.per_Month(df,Var='Removed_N' )

        
        figure1 = plt.figure()
        axB = figure1.add_axes([0.12, 0.1, 0.78, 0.40]) # renvoie un objet Axes
        axB.set_title('Tchad- Moyenne  des Cas par moi ')
        axB.patch.set_color(gb.Fond_Color)
        axB.set_ylabel( 'Moyenne')
        axB.set_xlabel( 'Données du 19 Mars 20 au ' + str(gb.date.day ) +' ' + ' '+ gb.Moi_encours+' ' + ' '+ str(gb.date.year))
        axB.grid()
        
        kwargs = {'marker':"o", 'ls':'--', 'lw' :.8,'capsize':1.2, 'elinewidth' :.8, 'markersize' : 1, 'markeredgewidth' : 2,
                  'drawstyle': 'default', 'solid_joinstyle':'round', 'solid_capstyle':'projecting'}
        axB.errorbar(gb.Moi, Moy_per_Moi, yerr=0,  label = 'Actif' , color = gb.Actif_Color , ecolor = gb.Actif_Color ,
                     markerfacecolor = gb.Actif_Color , markeredgecolor = gb.Actif_Color,**kwargs )
        axB.errorbar(gb.Moi, P_Moy_per_Moi, yerr= 0, label = 'I(t)=Positif' , color = gb.Posi_Color , ecolor = gb.Posi_Color ,
                     markerfacecolor = gb.Posi_Color , markeredgecolor = gb.Posi_Color,xuplims=True,**kwargs )

        axB.errorbar(gb.Moi, Rem_Moy_per_Moi, yerr= 0, label = 'R(t)=Removed' , color = gb.Dec_Color , ecolor = gb.Dec_Color ,
                     markerfacecolor = gb.Dec_Color , markeredgecolor = gb.Dec_Color,**kwargs )
       
        axB.legend(framealpha = 0.02, loc = 2, prop={'size':8})

        plt.savefig('Tchad_Monthly_Mean_Case.png')
        plt.show()
        return


def plot_Evolution_Covid_19_Tchad():
        props = dict( boxstyle = 'round', facecolor = 'wheat', alpha = 0.5)
        kwargs = dict( ls = '--', lw =.5 )
        kwargs1 = dict( ls='--', lw = .2 )
        kwargs2 = dict(fontsize = 9,  verticalalignment = 'top', bbox = props, color = gb.Actif_Color)
        kwargs3 = dict(ls='--', color='k',lw = 0.7)
        kwargs4= dict(fontsize=8, color = 'k')
        Decal_Y = .09
        figure = plt.figure()

        axG = figure.add_axes([0.13, 0.52, 0.68, 0.40]) # renvoie un objet axes
        axG.set_title(' (G)- '+ td.Title_1)
        axG.patch.set_color(gb.Fond_Color)
        axG.set_ylim([-0.2,1.2])
        axG.set_xlim([-5,td.t_infty+4])
        axG.set_ylabel( gb.nb_personne_label)
        axG.set_xlabel( td.jour_label+ '( ' +str(td.Long)+ gb.jours+ ' )')
        axG.plot(td.jr, td.Actif_N, label=gb.actif_label, color =gb.Actif_Color,ls='-', lw = .8)
        axG.plot(td.jr, td.new_cas_N, label = gb.positif_label ,color = gb.Posi_Color,lw=.6, ls = '--' )
        axG.plot(td.jr[30:], td.tau*td.Vec_To_Pos_N[30:], label = gb.taux_positif_label, color = gb.Posi_Color, ls = '-',lw = .9)
        axG.plot(td.jr[30:], td.tau*td.Vec_To_Gue_N[30:], label = gb.taux_gueris_label,color = gb.Gue_Color,ls = '--',lw = .9)
        axG.plot(td.jr,td.rem_N , label= gb.removed_label , color = gb.Gue_Color, **kwargs1)
        axG.plot([td.jr[ td.Mai20_PI], td.jr[ td.Mai20_PI]], [0, td.Mai20_Pic/td.Max_Actif],**kwargs3)
        axG.text(34, -0.10, td.Mai20_Pic_Date ,**kwargs4)
        axG.text(td.jr[td.Mai20_PI], td.Mai20_Pic/td.Max_Actif + Decal_Y, str(td.Mai20_Pic), **kwargs2 )

        axG.plot([td.jr[ td.Juillet20_MI], td.jr[ td.Juillet20_MI]], [0, td.Juillet20_Min/td.Max_Actif], **kwargs3)
        axG.text(112, -0.15, td.Juillet20_Min_Date ,fontsize=8, color = 'k')
        axG.text(td.jr[td.Juillet20_MI], td.Juillet20_Min/td.Max_Actif+ Decal_Y, str(td.Juillet20_Min),**kwargs2)

        axG.plot([td.jr[td.Oct20_PI], td.jr[ td.Oct20_PI]], [0, td.Oct20_Pic/td.Max_Actif],**kwargs3)
        axG.text(191, -0.10, td.Oct20_Pic_Date ,fontsize= 8, color = 'k')
        axG.text(td.jr[ td.Oct20_PI], td.Oct20_Pic/td.Max_Actif+ Decal_Y, str(td.Oct20_Pic), **kwargs2)

        axG.plot([td.jr[ td.Decembre20_MI], td.jr[ td.Decembre20_MI]], [0, td.Decembre20_Min/td.Max_Actif],**kwargs3)
        axG.text(260, -0.15, td.Decembre20_Min_Date ,fontsize=6, color = 'k')
        axG.text(td.jr[ td.Decembre20_MI], td.Decembre20_Min/td.Max_Actif+ Decal_Y, str(td.Decembre20_Min),**kwargs2)
         
        axG.plot([td.jr[ td.Jan21_PI], td.jr[ td.Jan21_PI]], [0, td.Jan21_Pic/td.Max_Actif],**kwargs3)
        axG.text(319, -0.10, td.Jan21_Pic_Date ,fontsize=8, color = 'k')
        axG.text(td.jr[ td.Jan21_PI], td.Jan21_Pic/td.Max_Actif+ Decal_Y, str(td.Jan21_Pic),**kwargs2)
        
        axG.plot([td.jr[ td.Juin21_MI], td.jr[ td.Juin21_MI]], [0, td.Juin21_Min/td.Max_Actif], **kwargs3)
        axG.text(417, -0.15, td.Juin21_Min_Date ,fontsize=8, color = 'k')
        axG.text(td.jr[ td.Juin21_MI], td.Juin21_Min/td.Max_Actif+ Decal_Y, str(td.Juin21_Min),**kwargs2)
                  
        axG.legend(framealpha = 0.02, loc = 2, prop={'size':8})
        axG.grid()
        
        jourz = np.asarray(td.jr[-7:])
        Actifz=td.Actif[-7:]

        axH = figure.add_axes([0.58, 0.70, 0.20, 0.15])
        axH.patch.set_alpha(0.5)
        axH.set_title('(H)- '+ gb.Title_2  ,fontsize=10)
        axH.plot(jourz, Actifz, label=gb.actif_label , color =gb.Actif_Color ,ls='-', lw = .8)
        axH.set_xticks([])
        axH.set_yticks([])
        axH.grid()

        axI = figure.add_axes([0.1, 0.1, 0.45, 0.30]) # renvoie un objet axes
        axI.patch.set_color(gb.Fond_Color)
        axI.grid(True)
        axI.text(193,0.97, '(I)- '+gb.Title_cummul,fontsize=10, color = 'k')
        #axI.text(145, 0.8, '"*" = Cumulé', fontsize=10, color = 'k')
        axI.set_ylim([-0.2,1.1])
        axI.set_xlim([-5,td.t_infty+4])

        axI.plot(td.jr,td.Tl_Ech_N, label=gb.ech_label,color = gb.Ech_Color)
        axI.plot(td.jr, td.Tl_Cas_Pos_N, label=gb.positif_label, color = gb.Posi_Color)
        axI.plot(td.jr, td.Tl_Gue_N, label=gb.gueri_label, color = gb.Gue_Color)
        axI.plot(td.jr, td.Tl_Cas_Dec_N, label=gb.deces_label,color = gb.Dec_Color)
        axI.set_xlabel( td.jour_label + '(' +str(td.Long)+ gb.jours+ ' )')
        axI.legend()
        axI.legend(framealpha = 0.02, loc=2, prop={'size':8})
        axI.plot([td.jr[ td.Mai20_PI], td.jr[ td.Mai20_PI]], [0, .4], ls='--', color='k',lw = 0.7)
        axI.text(31, -0.10, td.Mai20_Pic_Date ,fontsize=6, color = 'k')

        axI.plot([td.jr[ td.Juillet20_MI], td.jr[ td.Juillet20_MI]], [0, .4], ls='--', color='k',lw = 0.7)
        axI.text(108, -0.15, td.Juillet20_Min_Date ,fontsize=6, color = 'k')

        axI.plot([td.jr[ td.Oct20_PI], td.jr[ td.Oct20_PI]], [0, .6], ls='--', color='k',lw = 0.7)
        axI.text(187, -0.10, td.Oct20_Pic_Date ,fontsize= 6, color = 'k')

        axI.plot([td.jr[ td.Decembre20_MI], td.jr[ td.Decembre20_MI]], [0, .6], ls='--', color='k',lw = 0.7)
        axI.text(260, -0.15, td.Decembre20_Min_Date ,fontsize=6, color = 'k')

        axI.plot([td.jr[ td.Jan21_PI], td.jr[ td.Jan21_PI]], [0, .7], ls='--', color='k',lw = 0.7)
        axI.text(303, -0.10, td.Jan21_Pic_Date ,fontsize=6, color = 'k')

        axI.plot([td.jr[ td.Juin21_MI], td.jr[ td.Juin21_MI]], [0, 1.04], ls='--', color='k',lw = 0.7)
        axI.text(417, -0.15, td.Juin21_Min_Date ,fontsize=6, color = 'k')


        axJ = figure.add_axes([0.68, 0.1, 0.28, 0.26])
        axJ.patch.set_color(gb.Fond_Color)
        axJ.text(40,0.12, '(J)- ',fontsize=10, color = 'k')
        n_new_cas, bins_new_cas, patches_new_cas = axJ.hist(td.new_cas, bins = 45, density=True, color = gb.Posi_Color, edgecolor = 'blue')
        axJ.plot( bins_new_cas[1:],n_new_cas, '--')
        axJ.set_xlabel( gb.positif_label)
        axJ.set_ylabel(gb.proba_label)
        axJ.set_ymargin(1)
        axJ.set_ylim([-0.0,0.1640])
        axJ.set_yticks([])

        axK = figure.add_axes([0.82, 0.36, 0.16, 0.56]) # renvoie un objet axes
        axK.set_title('(K)- '+ gb.totaux_label+'(%)')
        axK.patch.set_color(gb.Fond_Color)
        axK.text(0.02, 0.93, gb.ech_label , fontsize=10, color = gb.Ech_Color )
        axK.text(0.03, 0.86,  str(td.Max_Tl_Ech) + ' ' +'('+str(td.To_Ech) +'%'+')', fontsize= 9, color = gb.Ech_Color)
        axK.text(0.02, 0.79, gb.positif_label , fontsize=10, color = gb.Posi_Color )
        axK.text(0.03, 0.72,  str(td.Max_Tl_Cas_Pos+ td.adj_Pos)+ ' ' +'('+str(td.To_Pos) +'%'+')', fontsize= 10, color = gb.Posi_Color)
        axK.text(0.02, 0.649, gb.gueri_label , fontsize=10, color = gb.Gue_Color )
        axK.text(0.03, 0.579,  str(td.Max_Tl_Gue + td.adj_Gue)+ '('+str(td.To_Gue) +'%'+')', fontsize=10, color = gb.Gue_Color)
        axK.text(0.02, 0.509, gb.actif_label , fontsize=10, color = gb.Actif_Color )
        axK.text(0.03, 0.439, str(df.loc[df.index.stop-1,"Actif"]+ td.adj_inf)+ ' ' +'('+str(td.To_Actif) +'%'+')', fontsize=10, color =gb.Actif_Color)
        axK.text(0.02, 0.369, gb.deces_label , fontsize=10, color = gb.Dec_Color )
        axK.text(0.03, 0.299,  str(td.Max_Tl_Dec+ td.adj_Dec)+ ' ' +'('+str(td.To_Dec) +'%'+')', fontsize=10, color =gb.Dec_Color)

        axK.set_xticks([])
        axK.set_yticks([])
        plt.savefig('Tchad_Covid-19_Outbreak.png')
        #figure.savefig('Evolution_Covid-19_TCHAD.png')
        plt.show()


def Evaluation_Aire_Vague():
	delta = 0.1
	Aire_Vague_1 = np.trapz(Actif_N[td.LV1_I:td.RV1_I] , td.jr[td.LV1_I:td.RV1_I], dx=delta)
	Aire_Vague_2 = np.trapz(Actif_N[td.LV2_I:td.RV2_I] , td.jr[td.LV2_I:td.RV2_I], dx=delta)
	Aire_Vague_3 = np.trapz(Actif_N[td.LV3_I:td.RV3_I] , td.jr[td.LV3_I:td.RV3_I], dx=delta)
	Aire_Totale = np.trapz(Actif_N , td.jr, dx = delta)	
	To_Vague_1 = Aire_Vague_1*100/Aire_Totale ; To_Vague_1 = round(To_Vague_1 ,2)
	To_Vague_2 = Aire_Vague_2*100/Aire_Totale ; To_Vague_2 = round(To_Vague_2 ,2)
	To_Vague_3 = Aire_Vague_3*100/Aire_Totale ; To_Vague_3 = round(To_Vague_3 ,2)
	Aire_Vague_1= round( Aire_Vague_1, 2) ; Aire_Vague_2= round( Aire_Vague_2, 2); Aire_Vague_3= round( Aire_Vague_3, 2)	
	Aire_Totale= round( Aire_Totale, 2) 
	
	print('Aire_Vague_1=', Aire_Vague_1,"("+str(To_Vague_1)+"%)" ,'Aire_Vague_2 =', Aire_Vague_2,"("+str(To_Vague_2)+"%)", 'Aire_Vague_3 =' ,Aire_Vague_3,"("+str(To_Vague_3)+"%)", 'Aire_Totale = ', Aire_Totale )
	
	return  None 
