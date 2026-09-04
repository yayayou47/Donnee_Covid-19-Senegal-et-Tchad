#! /usr/bin/env python
# -*- coding: utf-8 -*-
#-------------------------------------------------
#-  (c) Yaya Youssouf  y.youssouf.47@gmail.com 
#  Created : 1/04/2020
#  Last update: 27/07/2021
#-------------------------------------------------
#-------------------------------------------------


import matplotlib.pyplot as plt
import numpy as np
import covid_module as cm
import senegal_module as sm
import tchad_module as tm

########## STARTING PROGRAMM #####################

#Mode= input("""Appuer 'f' pour FRANCAIS et 'a' pour l'AANGLAIS \n """)
plt.close('all')
time_2pi = np.linspace(0, 2*np.pi, 100)
sinus_abs = np.abs( np.sin(time_2pi))
gb =  cm.Global_Variable()
fn =  cm.Fonction()
fn.condition_normalize = 1

#input('Choose Normalization Condition \n Ecricre 0 pour une normalisatin max et autre chiffre sinon ( i.e. Normalization centré pour Fourier Analysis and so on ...f \n  ')

sn = sm.Var_Senegal()
td = tm.Var_Tchad()


def Update_Senegal():
        test = input('Are you Sure To Update DATA ? Y or N \n ')
        if test == 'Y':
                fn.Update_Data_Senegal_Csv(sn.D_Debut,sn.D_fin, sn.Ech, sn.Posi, sn.Imp, sn.Con ,sn.Com, sn.Gue, sn.Grave, sn.Dec, sn.Vac )
        else: pass

        return None
def Update_Tchad():
	fn.Update_Data_Tchad_Csv(td.D_Debut,td.D_fin, td.Ech, td.Posi,td.Gue, td.Dec)
	return None

# Lod data
df = sn.df
df1 = td.df


def  plot_Per_Month():
        Moy_per_Moi , Std_per_Moi = fn.per_Month(df, Var=  "Actif_N")
        P_Moy_per_Moi , P_Std_per_Moi = fn.per_Month(df,Var='Positifs_N' )
        Rem_Moy_per_Moi , Rem_Std_per_Moi = fn.per_Month(df,Var='Removed_N' )

        td_Moy_per_Moi , td_Std_per_Moi = fn.per_Month(df1, Var=  "Actif_N")
        td_P_Moy_per_Moi , td_P_Std_per_Moi = fn.per_Month(df1,Var='Positifs_N' )
        td_Rem_Moy_per_Moi , td_Rem_Std_per_Moi = fn.per_Month(df1,Var='Removed_N' )

        Decembre =  gb.Moi[-1]; Janvier =  gb.Moi[0]
        figure1 = plt.figure()
        axU = figure1.add_axes([0.12, 0.57, 0.78, 0.30]) # renvoie un objet Axes
        axU.set_title('(U)- '+sn.Title_3)
        axU.patch.set_color(gb.Fond_Color)
        axU.set_ylabel( gb.moy_label )
        axU.set_xlabel( sn.data_label + '( ' +str(sn.Long)+ gb.jours+ ' )'  )
        axU.grid()
        
        kwargs = {'marker':"o", 'ls':'--', 'lw' :.8,'capsize':1.2, 'elinewidth' :.8, 'markersize' : 1, 'markeredgewidth' : 2,
                  'drawstyle': 'default', 'solid_joinstyle':'round', 'solid_capstyle':'projecting'}
        axU.errorbar(gb.Moi, Moy_per_Moi, yerr=0,  label = gb.actif_label  , color = gb.Actif_Color , ecolor = gb.Actif_Color ,
                     markerfacecolor = gb.Actif_Color , markeredgecolor = gb.Actif_Color,**kwargs )
        axU.errorbar(gb.Moi, P_Moy_per_Moi, yerr= 0, label = gb.positif_label+' I(t)' , color = gb.Posi_Color , ecolor = gb.Posi_Color ,
                     markerfacecolor = gb.Posi_Color , markeredgecolor = gb.Posi_Color,xuplims=True,**kwargs )

        axU.errorbar(gb.Moi, Rem_Moy_per_Moi, yerr= 0, label = gb.removed_label + ' R(t)' , color = gb.Gue_Color , ecolor = gb.Gue_Color ,
                     markerfacecolor = gb.Gue_Color , markeredgecolor = gb.Gue_Color,**kwargs )
       
        axU.legend(framealpha = 0.02, loc = 2, prop={'size':8})

        axV = figure1.add_axes([0.12, 0.1, 0.78, 0.30]) # renvoie un objet Axes
        axV.set_title('(V)- ' + td.Title_3)
        axV.patch.set_color(gb.Fond_Color)
        axV.set_ylabel( gb.moy_label )
        axV.set_xlabel( td.data_label + '( ' +str(td.Long)+ gb.jours+ ' )'  )
        axV.grid()
        
        kwargs = {'marker':"o", 'ls':'--', 'lw' :.8,'capsize':1.2, 'elinewidth' :.8, 'markersize' : 1, 'markeredgewidth' : 2,
                  'drawstyle': 'default', 'solid_joinstyle':'round', 'solid_capstyle':'projecting'}
        axV.errorbar(gb.Moi, td_Moy_per_Moi, yerr=0,  label = gb.actif_label , color = gb.Actif_Color , ecolor = gb.Actif_Color ,
                     markerfacecolor = gb.Actif_Color , markeredgecolor = gb.Actif_Color,**kwargs )
        axV.errorbar(gb.Moi, td_P_Moy_per_Moi, yerr= 0, label = gb.positif_label+' I(t)' , color = gb.Posi_Color , ecolor = gb.Posi_Color ,
                     markerfacecolor = gb.Posi_Color , markeredgecolor = gb.Posi_Color,xuplims=True,**kwargs )

        axV.errorbar(gb.Moi, td_Rem_Moy_per_Moi, yerr= 0, label = gb.removed_label + ' R(t)' , color = gb.Gue_Color , ecolor = gb.Gue_Color ,
                     markerfacecolor = gb.Gue_Color , markeredgecolor = gb.Gue_Color,**kwargs )
       
        axV.legend(framealpha = 0.02, loc = 1, prop={'size':8})
        plt.savefig('Chad-Senegal_Monthly_Mean_Case.png')
        plt.show()
        return 



def plot_FourierAn_Senegal():
        # DONNEES SUR LES FRANSFORMEES DE FOURRIER
        kwargs = dict(ls='--', lw = 0.7)
        props = dict( boxstyle = 'round', facecolor = 'wheat', alpha = 0.5)
        kwargs2 = dict(fontsize = 8,  verticalalignment = 'top', bbox = props)
        kwargs4 = dict(fontsize = 8,  verticalalignment = 'top', bbox = props, color = gb.Actif_Color)
        kwargs3 = dict(ls='--', color='k',lw = 0.7)
        kwargs5= dict(fontsize=8, color = 'k')
        quiver_args = dict(angles ='xy', scale =5, scale_units ='inches')
        Decal_Y = .09
         # Pour normalisation centré
        #Decal_Date = -1.5 ; delta_A = 0.79; delta_S = 1.89 ; delta_I = 1.75 ; delta_R = 1.43
        
        # Pour normalisation max
        Decal_Date = -1.5 ; delta_A = 0.79; delta_S = 3.8 ; delta_I = 2.31 ; delta_R = 2.7
        X1= .09; P1 =.81 ; H1 =.22 
        
        [freq_Actif_N , PSD_N_Actif_N, Filt_Actif_N, mask_Actif_N] = fn.Fourier_Filter ( sn.Actif_N, delta_A, sn.Long)
        [freq_susep_N , PSD_N_susep_N, Filt_susep_N, mask_susep_N] = fn.Fourier_Filter ( sn.susep_N, delta_S, sn.Long)
        [freq_new_cas_N , PSD_N_new_cas_N, Filt_new_cas_N, mask_new_cas_N] = fn.Fourier_Filter ( sn.new_cas_N, delta_I, sn.Long)
        [freq_rem_N , PSD_N_rem_N, Filt_rem_N, mask_rem_N] = fn.Fourier_Filter ( sn.rem_N, delta_R, sn.Long)
        I_vague1 = Filt_new_cas_N[sn.LV1_I:sn.RV1_I+sn.delay_Removed]
       #Quiver component
        R_vague1 = Filt_rem_N[sn.LV1_I-sn.delay_Removed:sn.RV1_I]
        I_vague2 = Filt_new_cas_N[sn.LV2_I:sn.RV2_I+sn.delay_Removed]
        R_vague2 = Filt_rem_N[sn.LV2_I-sn.delay_Removed:sn.RV2_I]
        I_vague3 = Filt_new_cas_N[sn.LV3_I:sn.RV3_I+sn.delay_Removed]
        R_vague3 = Filt_rem_N[sn.LV3_I-sn.delay_Removed:sn.RV3_I]
        Start = 10
        fin = min( len(R_vague1), len(R_vague2),len(R_vague3))-Start
        Per = 7
        
        [VI_vague1, VR_vague1]= fn.normalize_Vector(I_vague1[Start+1:fin:Per]-I_vague1[Start:fin-1:Per], R_vague1[Start+1:fin:Per]- R_vague1[Start:fin-1:Per])
        [VI_vague2, VR_vague2]= fn.normalize_Vector(I_vague2[Start+1:fin:Per]-I_vague2[Start:fin-1:Per], R_vague2[Start+1:fin:Per]- R_vague2[Start:fin-1:Per])
        [VI_vague3, VR_vague3]= fn.normalize_Vector(I_vague3[Start+1:fin:Per]-I_vague3[Start:fin-1:Per], R_vague3[Start+1:fin:Per]- R_vague3[Start:fin-1:Per])

        figure2 = plt.figure()	
        axL = figure2.add_axes([.1, .5, .85, .4]) # renvoie un objet Axes
        axL.patch.set_color(gb.Fond_Color)
        axL.set_xlabel( sn.jour_label)
        axL.set_ylabel('Centred '+ gb.nb_personne_label)
        axL.grid(True)
        #axL.set_ylim([-1.76,4.12]) # Pour normalisation max
        axL.set_ylim([-0.1,1.04])  # Pour normalisation centré
        #axL.set_xlim([-5,sn.t_infty+4])
        axL.set_title('(L)- '+ gb.Title_Fit)
        #axL.text(254,.849, '(L)',fontsize=12, color = 'k')
        axL.plot(sn.jr , Filt_Actif_N, ls = '-', lw = .8 , color = gb.Actif_Color , label = gb.actif_label )
        axL.plot(sn.jr , sn.Actif_N, ls = '--', lw = .3 , color = gb.Actif_Color  )	
        axL.plot(sn.jr , Filt_susep_N,  ls = '-', lw = .8  , color = gb.Ech_Color  )	
        axL.plot(sn.jr , sn.susep_N,  ls = '--', lw = .3 , color = gb.Ech_Color, label = gb.susep_label + ' (S)')	
        axL.plot(sn.jr , Filt_new_cas_N, ls = '-', lw = .8 , color = gb.Posi_Color )
        axL.plot(sn.jr , sn.new_cas_N, ls = '--', lw = .3 , color = gb.Posi_Color , label = gb.positif_label + ' (I)' )
        axL.plot(sn.jr , Filt_rem_N, ls = '-', lw = .8 , color = gb.Gue_Color , label = gb.removed_label + ' (R)')
        axL.plot(sn.jr , sn.rem_N, ls = '--', lw = .3 , color = gb.Gue_Color  )
        axL.plot([sn.jr[sn.Juin20_PI], sn.jr[ sn.Juin20_PI]], [0, sn.Juin20_Pic/sn.Max_Actif], color='k',**kwargs )
        axL.text(72, -0.10 + Decal_Date, sn.Juin20_Pic_Date ,**kwargs5)
        #axL.text(sn.jr[sn.Juin20_PI], sn.Juin20_Pic/sn.Max_Actif + Decal_Y, str(sn.Juin20_Pic) , **kwargs4)
        
        axL.plot([sn.jr[ sn.Aout20_PI], sn.jr[ sn.Aout20_PI]], [-1.2, sn.Aout20_Pic/sn.Max_Actif], **kwargs3)
        axL.text(150, -0.10 + Decal_Date, sn.Aout20_Pic_Date, **kwargs5)
        #axL.text(sn.jr[ sn.Aout20_PI], sn.Aout20_Pic/sn.Max_Actif + Decal_Y, str(sn.Aout20_Pic),**kwargs4)
        
        axL.plot([sn.jr[sn.Nov20_MI], sn.jr[sn.Nov20_MI]], [-1.2, sn.Nov20_min/sn.Max_Actif], **kwargs3)
        axL.text(231, -0.15 + Decal_Date, sn.Nov20_min_Date, **kwargs5)
        #axL.text(sn.jr[sn.Nov20_MI], sn.Nov20_min/sn.Max_Actif+ Decal_Y, str(sn.Nov20_min),**kwargs4)
        
        axL.plot([sn.jr[ sn.Fev21_PI], sn.jr[ sn.Fev21_PI]], [-1.2, sn.Fev21_Pic/sn.Max_Actif],**kwargs3)
        axL.text(332, -0.10 + Decal_Date, sn.Fev21_Pic_Date, **kwargs5)
        #axL.text(sn.jr[ sn.Fev21_PI], sn.Fev21_Pic/sn.Max_Actif+ Decal_Y, str(sn.Fev21_Pic),**kwargs4)
        
        axL.plot([sn.jr[ sn.Avril21_MI], sn.jr[ sn.Avril21_MI]], [-1.2, sn.Avril21_min/sn.Max_Actif], **kwargs3)
        axL.text(398, -0.15 + Decal_Date, sn.Avril21_min_Date,**kwargs5)
        #axL.text(sn.jr[ sn.Avril21_MI], sn.Avril21_min/sn.Max_Actif+ Decal_Y, str(sn.Avril21_min),**kwargs4)

        axL.plot([sn.jr[ sn.Aout21_PI], sn.jr[ sn.Aout21_PI]], [-1.2, sn.Aout21_Pic/sn.Max_Actif], **kwargs3)
        axL.text(507, -0.10 + Decal_Date, sn.Aout21_Pic_Date, **kwargs5)
        #axL.text(sn.jr[ sn.Aout21_PI],sn.Aout21_Pic/sn.Max_Actif+ Decal_Y, str(sn.Aout21_Pic),**kwargs4)
        axL.legend(framealpha = 0.02, loc = 2, prop={'size':8})

        

        axM = figure2.add_axes([.1, .1, .45, .3])        
        axM.patch.set_color(gb.Fond_Color)
        axM.grid(True)
        #axM.set_xlim([0.0, .025])
        #axM.set_ylim([0.0, 1.05])
        axM.set_xlabel( gb.frequence_label + ' (Hz)' , fontsize = 8 )
        axM.set_ylabel( 'Relative Power Spectrum Density (dB)', fontsize = 8 )
        axM.text(.06,2.82, '(M)',fontsize=12, color = 'k')
        #axM.plot(freq_Actif_N[mask_Actif_N], PSD_N_Actif_N[mask_Actif_N], label = gb.actif_label , color = gb.Actif_Color,**kwargs )
        axM.plot(freq_susep_N[mask_susep_N], PSD_N_susep_N[mask_susep_N], label = gb.susep_label + '(S) ', color = gb.Ech_Color, **kwargs)	
        axM.plot(freq_new_cas_N[mask_new_cas_N], PSD_N_new_cas_N[mask_new_cas_N],label= gb.positif_label+ ' (I)' , color = gb.Posi_Color, **kwargs)
        #axM.plot(freq_rem_N[mask_rem_N], PSD_N_rem_N[mask_rem_N], label = gb.removed_label+ '(R)', color = gb.Gue_Color, **kwargs)
        #axM.text(.0085, .151, "Relative PSD (dB) = Power Spectrum Density",**kwargs2)
        axM.legend(framealpha = 0.02, loc = 3, prop={'size':8})

        axP = figure2.add_axes([.38, .70, .13, .13]) # renvoie un objet Axes
        axP.patch.set_color(gb.Fond_Color)
        axP.set_xticks([])
        axP.set_yticks([])
        axP.set_title('(P)- ' + gb.Title_Amplitude_Treshold, fontsize = 10)
        #axP.text( X1, P1, '(P)- ' + 'Amplitude', fontsize = 10)
        #axP.text( X1, P1-H1, '   ' + 'Treshhold', fontsize = 10)
        axP.text( X1,P1-0*H1, r' $\delta_A$ = ' + str( delta_A))
        axP.text( X1,P1-1*H1, r' $\delta_S$ = ' + str( delta_S))
        axP.text( X1,P1-2*H1, r' $\delta_I $ = ' + str( delta_I))
        axP.text( X1,P1-3*H1, r' $\delta_R $ = ' + str( delta_R))
        

        axN = figure2.add_axes([.65, .1, .3, .3])
        axN.patch.set_color(gb.Fond_Color)
        axN.grid(True)
        axN.text( 0.33, 0.079, '(N)', fontsize= 12, color = 'k')
        axN.set_ylabel(gb.removed_label+ '(R)') ; axN.set_xlabel(gb.positif_label + '(I)') 
        axN.plot(I_vague1 , R_vague1, label = gb.vague1_label ,  lw = .8 , color = gb.Gue_Color )
        axN.plot(I_vague2 , R_vague2,label = gb.vague2_label , ls ='-', lw = .8 , color= gb.Posi_Color)  # Dash dot line
        axN.plot( I_vague3 , R_vague3,label = gb.vague3_label , lw = .8 , color = gb.Actif_Color) # plus marker
        Q1 = axN.quiver(I_vague1[Start:fin-1:Per], R_vague1[Start:fin-1:Per],  VI_vague1, VR_vague1,color = gb.Gue_Color, **quiver_args)
        #axN.quiverkey(Q1, X=0.3, Y=1.1,U=1, label = "Label")
        Q2 = axN.quiver(I_vague2[Start:fin-1:Per], R_vague2[Start:fin-1:Per],  VI_vague2, VR_vague2, color = gb.Posi_Color,**quiver_args)
        #axN.quiverkey(Q2, X=0.3, Y=1.1,U=1, label = "Label")
        Q3 = axN.quiver(I_vague3[Start:fin-1:Per], R_vague3[Start:fin-1:Per],  VI_vague3, VR_vague3,color = gb.Actif_Color, **quiver_args)
        #axN.quiverkey(Q3, X=0.3, Y=1.1,U=1, label = "Label")
        
        axN.legend(framealpha = 0.05, loc = 1, prop={'size':8})
        plt.savefig('Senegal_Fourier_Analysis_Covid-19.png')

        figure3 = plt.figure()
        axR = figure3.gca ( projection = "3d")
        axR.patch.set_color(gb.Fond_Color)
        axR.set_title(sn.Title_4 )
        axR.set_xlabel(gb.susep_label+'(S)',  color = gb.Ech_Color, fontsize =12)
        axR.set_ylabel(gb.actif_label+' (I)', color = gb.Actif_Color, fontsize = 12)
        axR.set_zlabel(gb.removed_label+' (R)', color = gb.Gue_Color, fontsize = 12)
        axR.tick_params('x', colors = gb.Ech_Color )	
        axR.tick_params('y', colors = gb.Actif_Color )
        axR.tick_params('z', colors = gb.Gue_Color )
        axR.grid(True)
        axR.plot ( Filt_susep_N[sn.LV2_I-sn.delay_Removed:sn.RV2_I] , Filt_new_cas_N[sn.LV2_I-sn.delay_Removed:sn.RV2_I] , Filt_rem_N[sn.LV2_I-sn.delay_Removed:sn.RV2_I] , ls = '--',  label = 'ty')
        plt.savefig('Senegal_SIR_Covid-19.png')
        plt.show()
        return  

def plot_Evolution_Covid_19_Senegal():
        props = dict( boxstyle = 'round', facecolor = 'wheat', alpha = 0.5)
        kwargs = dict( ls = '--', lw =.5 )
        kwargs1 = dict( ls='--', lw = .2 )
        kwargs2 = dict(fontsize = 8,  verticalalignment = 'top', bbox = props, color = gb.Actif_Color)
        kwargs3 = dict(ls='--', color='k',lw = 0.7)
        kwargs4= dict(fontsize=8, color = 'k')
        Decal_Y = .09
        figure1 = plt.figure()	
        axA = figure1.add_axes([0.13, 0.52, 0.68, 0.40]) # renvoie un objet Axes
        axA.set_title('(A)- '+ sn.Title_1)
        axA.patch.set_color(gb.Fond_Color)
        axA.set_ylim([-0.2,1.2])
        axA.set_xlim([-5,sn.t_infty+8])
        axA.set_ylabel( gb.nb_personne_label )
        axA.set_xlabel(sn.jour_label)
        axA.grid()
        axA.plot(sn.jr, sn.Actif_N, label= gb.actif_label , color = gb.Actif_Color ,ls='-', lw = .8 )
        axA.plot(sn.jr, sn.new_cas_N, label = gb.positif_label  ,color = gb.Posi_Color,lw=.6, ls = '--')
        axA.plot(sn.jr, sn.cas_grave_N, label = gb.grave_label ,color = gb.Actif_Color,**kwargs  )
        axA.plot(sn.jr[40:], sn.Tau*sn.Vec_To_Pos_N[40:], label = gb.taux_positif_label , color = gb.Posi_Color , ls = '-',lw = .9 )
        axA.plot(sn.jr[40:], sn.Tau*sn.Vec_To_Gue_N[40:], label =gb.taux_gueris_label ,color = gb.Gue_Color, ls = '-',lw = .9 )
        #axA.plot(sn.jr,sn.rem_N , label= gb.removed_label , color = gb.Gue_Color, **kwargs1)
        #axA.plot(sn.jr, sn.RsurI_N , label = 'R/I', **kwargs1 )
        #axA.plot(sn.jr, test_fun1, label = 'test_fun(t)', ls='--', lw = .1)
        axA.legend(framealpha = 0.02, loc = 2, prop={'size':8})
        axA.plot([sn.jr[sn.Juin20_PI], sn.jr[ sn.Juin20_PI]], [0, sn.Juin20_Pic/sn.Max_Actif], color='k',**kwargs )
        axA.text(47, -0.10, sn.Juin20_Pic_Date ,**kwargs4)
        axA.text(sn.jr[sn.Juin20_PI], sn.Juin20_Pic/sn.Max_Actif + Decal_Y, str(sn.Juin20_Pic) , **kwargs2)
        axA.plot([sn.jr[ sn.Aout20_PI], sn.jr[ sn.Aout20_PI]], [0, sn.Aout20_Pic/sn.Max_Actif], **kwargs3)
        axA.text(150, -0.10, sn.Aout20_Pic_Date, **kwargs4)
        axA.text(sn.jr[ sn.Aout20_PI], sn.Aout20_Pic/sn.Max_Actif + Decal_Y, str(sn.Aout20_Pic),**kwargs2)
        axA.plot([sn.jr[sn.Nov20_MI], sn.jr[sn.Nov20_MI]], [0, sn.Nov20_min/sn.Max_Actif], **kwargs3)
        axA.text(231, -0.15, sn.Nov20_min_Date, **kwargs4)
        axA.text(sn.jr[sn.Nov20_MI], sn.Nov20_min/sn.Max_Actif+ Decal_Y, str(sn.Nov20_min),**kwargs2)
        axA.plot([sn.jr[ sn.Fev21_PI], sn.jr[ sn.Fev21_PI]], [0, sn.Fev21_Pic/sn.Max_Actif],**kwargs3)
        axA.text(321, -0.10, sn.Fev21_Pic_Date, **kwargs4)
        axA.text(sn.jr[ sn.Fev21_PI], sn.Fev21_Pic/sn.Max_Actif+ Decal_Y, str(sn.Fev21_Pic),**kwargs2)
        axA.plot([sn.jr[ sn.Avril21_MI], sn.jr[ sn.Avril21_MI]], [0, sn.Avril21_min/sn.Max_Actif], **kwargs3)
        axA.text(398, -0.15, sn.Avril21_min_Date, fontsize=8, color = 'k')
        axA.text(sn.jr[ sn.Avril21_MI], sn.Avril21_min/sn.Max_Actif+ Decal_Y , str(sn.Avril21_min),**kwargs2)
        axA.plot([sn.jr[ sn.Aout21_PI], sn.jr[ sn.Aout21_PI]], [0, sn.Aout21_Pic/sn.Max_Actif], **kwargs3)
        axA.text(493, -0.10, sn.Aout21_Pic_Date, **kwargs4)
        axA.text(sn.jr[ sn.Aout21_PI],sn.Aout21_Pic/sn.Max_Actif+ Decal_Y, str(sn.Aout21_Pic),**kwargs2)
        axA.plot([sn.jr[sn.Nov21_MI], sn.jr[sn.Nov21_MI]], [0, sn.Nov21_min/sn.Max_Actif], **kwargs3)
        axA.text(589, -0.18, sn.Nov21_min_Date, **kwargs4)
        axA.text(sn.jr[sn.Nov21_MI], sn.Nov21_min/sn.Max_Actif+ Decal_Y, str(sn.Nov21_min),**kwargs2)
        axA.plot([sn.jr[sn.Jan22_PI], sn.jr[sn.Jan22_PI]], [0, sn.Jan22_Pic/sn.Max_Actif], **kwargs3)
        axA.text(646, -0.10, sn.Jan22_Pic_Date, **kwargs4)
        axA.text(658,sn.Jan22_Pic/sn.Max_Actif+ Decal_Y, str(sn.Jan22_Pic),**kwargs2)
        axA.plot([sn.jr[sn.Juillet22_PI], sn.jr[sn.Juillet22_PI]], [0, sn.Juillet22_Pic/sn.Max_Actif], **kwargs3)
        axA.text(844, -0.10, sn.Juillet22_Pic_Date, **kwargs4)
        axA.text(876,sn.Juillet22_Pic/sn.Max_Actif+ Decal_Y+0.03, str(sn.Juillet22_Pic),**kwargs2)

        axB = figure1.add_axes([0.6, 0.74, 0.18, 0.13])
        axB.patch.set_alpha(0.5)
        axB.set_xticks([]) ; axB.set_yticks([]) ; axB.grid()
        axB.set_title('(B)- '+ gb.Title_2 ,fontsize=10)
        axB.plot(sn.jr[-7:], sn.Actif[-7:], label=gb.actif_label , color =gb.Actif_Color ,ls='-', lw = .8 )
        
        
        axD = figure1.add_axes([.1, .1, .50, .30]) # renvoie un objet Axes
        axD.patch.set_color(gb.Fond_Color)
        axD.grid(True)
        axD.text(276,69.97, '(D)- '+gb.Title_cumul,fontsize=10, color = 'k')
        axD.set_xlim([-5,sn.t_infty+4]) ;
        #axD.set_ylim([-.2,1.1])
        axD.set_xlabel(sn.jour_label)
        axD.set_ylabel(gb.cumul_label)
        
        axD.semilogy(sn.jr,sn.Tl_Ech,base=10, label= gb.ech_label ,color = gb.Ech_Color, ls='-',lw = 0.9)
        axD.semilogy(sn.jr, sn.Tl_Cas_Pos ,base=10, label= gb.positif_label , color = gb.Posi_Color, ls='-',lw = 0.9)
        axD.semilogy(sn.jr, sn.Tl_Gue, base=10,label= gb.gueri_label , color = gb.Gue_Color, ls='-',lw = 0.9)
        axD.semilogy(sn.jr, sn.Tl_Cas_Com ,base=10, label = gb.com_label , color = gb.Com_Color, ls='-',lw = 0.8)
        axD.semilogy(sn.jr, sn.Tl_Cas_Con ,base=10, label = gb.con_label , color = gb.Con_Color, ls='-',lw = 0.8)
        axD.semilogy(sn.jr, sn.Tl_Cas_Imp ,base=10, label = gb.importe_label ,color= gb.Imp_Color, ls='-',lw = 0.8)
        axD.semilogy(sn.jr, sn.Tl_Cas_Dec, base=10,label=gb.deces_label ,color = gb.Dec_Color, ls='-',lw = 0.9)
        axD.semilogy(sn.jr, sn.Tl_vaccines, base=10,label= gb.vaccine_label , color = 'k', ls='--',lw = 0.9)

        #axD.text(72, -0.10+1, sn.Juin20_Pic_Date ,fontsize=6, color = 'k')
        axD.plot([sn.jr[ sn.Aout20_PI], sn.jr[ sn.Aout20_PI]], [0+1, 10**5], **kwargs3)
        #axD.text(150, -0.10+1, sn.Aout20_Pic_Date, fontsize=6, color = 'k')
        axD.plot([sn.jr[ sn.Nov20_MI], sn.jr[ sn.Nov20_MI]], [0, 10**5], **kwargs3)
        #axD.text(231, -0.15+1, sn.Nov20_min_Date, fontsize=6, color = 'k')
        axD.plot([sn.jr[ sn.Fev21_PI], sn.jr[ sn.Fev21_PI]], [0, 10**5], **kwargs3)
        #axD.text(305, -0.10+1, sn.Fev21_Pic_Date, fontsize=6, color = 'k')
        axD.plot([sn.jr[ sn.Avril21_MI], sn.jr[ sn.Avril21_MI]], [0, 10**5], **kwargs3)
        #axD.text(398, -0.15+1, sn.Avril21_min_Date, fontsize=6, color = 'k')
        axD.plot([sn.jr[sn.Aout21_PI], sn.jr[ sn.Aout21_PI]], [0, 10**5], **kwargs3)
        #axD.text(477, -0.10+1, sn.Aout21_Pic_Date, fontsize=6, color = 'k')
        axD.plot([sn.jr[sn.Nov21_MI], sn.jr[sn.Nov21_MI]], [0, 10**5], **kwargs3)
        #axD.text(592, -0.15+1, sn.Nov21_min_Date, **kwargs4)
        axD.plot([sn.jr[sn.Jan22_PI], sn.jr[sn.Jan22_PI]], [0, 10**5], **kwargs3)
        #axD.text(656, -0.10+1, sn.Jan22_Pic_Date, **kwargs4)
        axD.legend(framealpha = 0.4, loc = 2, prop={'size':8})

        axE = figure1.add_axes([0.68, 0.1, 0.28, 0.26])
        axE.patch.set_color(gb.Fond_Color)
        axE.text(600,0.00724, '(E) - ',fontsize=10, color = 'k')
        n_new_cas, bins_new_cas, patches_new_cas = axE.hist(sn.new_cas, bins = 45, density=True, color = gb.Posi_Color, edgecolor = 	'blue')
        axE.plot( bins_new_cas[1:],n_new_cas, '--')
        xt = bins_new_cas[1:] ; al =1 ; kt =-1.2313 ; yt = al*xt**kt
        axE.plot(xt, yt, '--', color = 'green') 
        axE.set_xlabel( gb.positif_label )
        axE.set_ylabel( gb.proba_label )
        axE.set_ymargin(1)
        axE.set_xlim([-0.0,600]); axE.set_ylim([-0.0,0.01116])
        axE.set_yticks([])

        axC = figure1.add_axes([0.82, 0.30, 0.16, 0.64]) # renvoie un objet Axes
        axC.set_title('(C)- ' + gb.totaux_label+'(%)')
        axC.patch.set_color(gb.Fond_Color)
        axC.text(0.02, 0.95, gb.ech_label , fontsize=10, color = gb.Ech_Color )
        axC.text(0.03, 0.89,  str(sn.Max_Tl_Ech+sn.adj_Ech)+ ' ' +'('+str(sn.To_Ech) +'%'+')' , fontsize=9, color = gb.Ech_Color)
        axC.text(0.02, 0.83, gb.positif_label , fontsize=10, color = gb.Posi_Color )
        axC.text(0.03, 0.77,  str(sn.Max_Tl_Pos+sn.adj_Pos)+ ' ' +'('+str(sn.To_Pos) +'%'+')', fontsize=10, color = gb.Posi_Color)
        axC.text(0.02, 0.71, gb.gueri_label , fontsize=10, color = gb.Gue_Color )
        axC.text(0.03, 0.65 , str(sn.Max_Tl_Gue+sn.adj_gue)+ '('+str(sn.To_Gue) +'%'+')', fontsize=10, color = gb.Gue_Color)
        axC.text(0.02, 0.59, gb.actif_label, fontsize=10, color = gb.Actif_Color )
        axC.text(0.03, 0.53,  str(df.loc[df.index.stop-1,"Actif"]+ sn.adj_inf)+ ' ' +'('+str(sn.To_Actif) +'%'+')', fontsize=10, color 	=gb.Actif_Color)
        axC.text(0.02, 0.47, gb.deces_label , fontsize=10, color = gb.Dec_Color )
        axC.text(0.03, 0.41,  str(sn.Max_Tl_Dec+sn.adj_dec)+ ' ' +'('+str(sn.To_Dec) +'%'+')', fontsize=10, color =gb.Dec_Color)
        axC.text(0.02, 0.35, gb.con_label , fontsize=10, color = gb.Con_Color )
        axC.text(0.03, 0.29,  str(sn.Max_Tl_Con)+ ' ' +'('+str(sn.To_Con) +'%'+')', fontsize=10, color =gb.Con_Color)
        axC.text(0.00, 0.23, gb.com_label , fontsize=10, color = gb.Com_Color )
        axC.text(0.03, 0.17,  str(sn.Max_Tl_Com)+ ' ' +'('+str(sn.To_Com) +'%'+')', fontsize=10, color =gb.Com_Color)
        axC.text(0.02, 0.130, gb.importe_label , fontsize=8, color = gb.Imp_Color )
        axC.text(0.03, 0.091,  str(sn.Max_Tl_Imp)+ ' ' +'('+str(sn.To_Imp) +'%'+')', fontsize=8, color =gb.Imp_Color)
        axC.text(0.02, 0.059, gb.vaccine_label  , fontsize=8, color = 'k')
        axC.text(.03, .020, str(sn.Max_Tl_vac+sn.adj_vac)+ ' ' +'('+str(sn.To_Vac) +'%'+')', fontsize=8, color = 'k')
        axC.set_xticks([])
        axC.set_yticks([])
        plt.savefig('Senegal_'+ fn.name_fig_Evolution)
        plt.show()
        return
def plot_Evolution_Covid_19_Tchad():
        props = dict( boxstyle = 'round', facecolor = 'wheat', alpha = 0.5)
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
        axG.set_xlabel( td.jour_label)
        axG.plot(td.jr, td.Actif_N, label=gb.actif_label, color =gb.Actif_Color,ls='-', lw = .8)
        axG.plot(td.jr, td.new_cas_N, label = gb.positif_label ,color = gb.Posi_Color,lw=.6, ls = '--' )
        axG.plot(td.jr[30:], td.tau*td.Vec_To_Pos_N[30:], label = gb.taux_positif_label, color = gb.Posi_Color, ls = '-',lw = .9)
        axG.plot(td.jr[30:], td.tau*td.Vec_To_Gue_N[30:], label = gb.taux_gueris_label,color = gb.Gue_Color,ls = '--',lw = .9)
        #axG.plot(td.jr,td.rem_N , label= gb.removed_label , color = gb.Gue_Color, **kwargs1)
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
        
        axH = figure.add_axes([0.58, 0.70, 0.20, 0.15])
        axH.patch.set_alpha(0.5)
        axH.set_title('(H)- '+ gb.Title_2  ,fontsize=10)
        axH.plot(td.jr[-7:], td.Actif[-7:], label=gb.actif_label , color =gb.Actif_Color ,ls='-', lw = .8)
        axH.set_xticks([])
        axH.set_yticks([])
        axH.grid()

        axI = figure.add_axes([.1, .1, .45, .30]) # renvoie un objet axes
        axI.patch.set_color(gb.Fond_Color)
        axI.grid(True)
        axI.text(193,0.97, '(I)- '+gb.Title_cumul,fontsize=10, color = 'k')
        #axI.set_ylim([-0.2,1.1])
        axI.set_xlim([-5,td.t_infty+4])
        axI.set_xlabel( td.jour_label)
        axI.set_ylabel( gb.cumul_label )
        axI.semilogy(td.jr,td.Tl_Ech,base=10, label=gb.ech_label,color = gb.Ech_Color,lw = 0.9)
        axI.semilogy(td.jr, td.Tl_Cas_Pos,base=10, label=gb.positif_label, color = gb.Posi_Color,lw = 0.9)
        axI.semilogy(td.jr, td.Tl_Gue,base=10, label=gb.gueri_label, color = gb.Gue_Color,lw = 0.9)
        axI.semilogy(td.jr, td.Tl_Cas_Dec,base=10, label=gb.deces_label,color = gb.Dec_Color,lw = 0.9)
        axI.plot([td.jr[ td.Mai20_PI], td.jr[ td.Mai20_PI]], [0+1, 10**5], ls='--', color='k',lw = 0.7)
        #axI.text(31, -0.10, td.Mai20_Pic_Date ,fontsize=6, color = 'k')
        axI.plot([td.jr[ td.Juillet20_MI], td.jr[ td.Juillet20_MI]], [0+1, 10**5], ls='--', color='k',lw = 0.7)
        #axI.text(108, -0.15, td.Juillet20_Min_Date ,fontsize=6, color = 'k')
        axI.plot([td.jr[ td.Oct20_PI], td.jr[ td.Oct20_PI]], [0+1, 10**5], ls='--', color='k',lw = 0.7)
        #axI.text(187, -0.10, td.Oct20_Pic_Date ,fontsize= 6, color = 'k')
        axI.plot([td.jr[ td.Decembre20_MI], td.jr[ td.Decembre20_MI]], [0+1, 10**5], ls='--', color='k',lw = 0.7)
        #axI.text(260, -0.15, td.Decembre20_Min_Date ,fontsize=6, color = 'k')
        axI.plot([td.jr[ td.Jan21_PI], td.jr[ td.Jan21_PI]], [0+1, 10**5], ls='--', color='k',lw = 0.7)
        #axI.text(303, -0.10, td.Jan21_Pic_Date ,fontsize=6, color = 'k')
        axI.plot([td.jr[ td.Juin21_MI], td.jr[ td.Juin21_MI]], [0+1, 10**5], ls='--', color='k',lw = 0.7)
        #axI.text(417, -0.15, td.Juin21_Min_Date ,fontsize=6, color = 'k')
        axI.legend(framealpha = 0.02, loc=2, prop={'size':8})

        axJ = figure.add_axes([0.68, 0.1, 0.28, 0.26])
        axJ.patch.set_color(gb.Fond_Color)
        axJ.text(40,0.12, '(J)- ',fontsize=10, color = 'k')
        n_new_cas, bins_new_cas, patches_new_cas = axJ.hist(td.new_cas, bins = 45, density=True, color = gb.Posi_Color, edgecolor = 'blue')
        axJ.plot( bins_new_cas[1:],n_new_cas, '--')
        xt = bins_new_cas[1:] ; al =1 ; kt =-1.86 ; yt = al*xt**kt
        axJ.plot(xt, yt, '--', color = 'green') 
        axJ.set_xlabel( gb.positif_label)
        axJ.set_ylabel(gb.proba_label)
        axJ.set_ymargin(1)
        axJ.set_ylim([-0.0,0.1640])
        axJ.set_xlim([-0.0,51])
        axJ.set_yticks([])

        axK = figure.add_axes([0.82, 0.40, 0.16, 0.56]) # renvoie un objet axes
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
        
def plot_Monthly_Evolution_Covid_19_Tchad():
        props = dict( boxstyle = 'round', facecolor = 'wheat', alpha = 0.5)
        kwargs1 = dict( ls='--', lw = .2 )
        kwargs2 = dict(fontsize = 9,  verticalalignment = 'top', bbox = props, color = gb.Actif_Color)
        kwargs3 = dict(ls='--', color='k',lw = 0.7)
        kwargs4= dict(fontsize=8, color = 'k')
        Decal_Y = .09
        figure = plt.figure()
        jr= td.month_number_vector

        axGM = figure.add_axes([0.13, 0.52, 0.68, 0.40]) # renvoie un objet axes
        axGM.set_title(' (GM)- '+ td.Title_Monthly)
        axGM.patch.set_color(gb.Fond_Color)
        axGM.set_ylim([-0.2,1.2])
        #axGM.set_xlim([-5,td.t_infty+4])
        axGM.set_ylabel( gb.nb_personne_label)
        axGM.set_xlabel( td.month_label)
        axGM.plot(td.month_number_vector, td.Actif_MN, label=gb.actif_label, color =gb.Actif_Color,ls='-', lw = .8)
        axGM.plot(td.month_number_vector, td.new_cas_MN, label = gb.positif_label ,color = gb.Posi_Color,lw=.8, ls = '-' )
        axGM.plot(td.month_number_vector,td.Removed_MN , label= gb.removed_label , color = gb.Dec_Color, **kwargs1) 
        #axGM.plot(td.month_number_vector,td.Dec_MN , label= gb.deces_label , color = gb.Dec_Color, **kwargs1)
        axGM.plot([jr[2], jr[2]], [0, 223/td.Max_Actif_M],**kwargs3)
        axGM.text(1.5, -0.10, "Mai_20",**kwargs4)
        axGM.text(jr[2], 223/td.Max_Actif_M + Decal_Y, str(223), **kwargs2 )
        axGM.plot([jr[10], jr[10]], [0, 795/td.Max_Actif_M],**kwargs3)
        axGM.text(9.5, -0.10, "Jan_21",**kwargs4)
        axGM.text(jr[10], 795/td.Max_Actif_M + Decal_Y, str(795), **kwargs2 )
        axGM.plot([jr[17], jr[17]], [0, 9/td.Max_Actif_M],**kwargs3)
        axGM.text(15, -0.10, "Août_21",**kwargs4)
        axGM.text(jr[17], 9/td.Max_Actif_M + Decal_Y, str(9), **kwargs2 )
        axGM.plot([jr[20], jr[20]], [0, 343/td.Max_Actif_M],**kwargs3)
        axGM.text(18, -0.10, "Nov_21",**kwargs4)
        axGM.text(jr[20], 343/td.Max_Actif_M + Decal_Y, str(343), **kwargs2 )
        axGM.plot([jr[22], jr[22]], [0, 799/td.Max_Actif_M],**kwargs3)
        axGM.text(21, -0.10, "Jan_22",**kwargs4)
        axGM.text(jr[22], 799/td.Max_Actif_M + Decal_Y, str(799), **kwargs2 )
        axGM.legend(framealpha = 0.02, loc = 2, prop={'size':8})
        axGM.grid()
        

        axIM = figure.add_axes([.13, .1, .68, .30]) # renvoie un objet axes
        axIM.patch.set_color(gb.Fond_Color)
        axIM.grid(True)
        axIM.text(8.47,0.00035, '(IM)- '+gb.Title_cumul,fontsize=10, color = 'k')
        #axIM.set_ylim([-0.2,1.1])
        #axIM.set_xlim([-5,td.t_infty+4])
        axIM.set_xlabel( td.month_label)
        axIM.set_ylabel( gb.cumul_label )
        axIM.semilogy(td.month_number_vector,td.Tl_Ech_MN, base=10,label=gb.ech_label,color = gb.Ech_Color)
        axIM.semilogy(td.month_number_vector, td.Tl_Cas_Pos_MN,base=10, label=gb.positif_label, color = gb.Posi_Color)
        axIM.semilogy(td.month_number_vector, td.Tl_Cas_Dec_MN,base=10, label=gb.deces_label,color = gb.Dec_Color)
        axIM.legend(framealpha = 0.02, loc=1, prop={'size':8})


        axKM = figure.add_axes([0.82, 0.52, 0.16, 0.40]) # renvoie un objet axes
        axKM.set_title('(KM)- '+ gb.totaux_label+'(%)')
        axKM.patch.set_color(gb.Fond_Color)
        axKM.text(0.02, 0.93, gb.ech_label , fontsize=10, color = gb.Ech_Color )
        axKM.text(0.03, 0.84,  str(td.Max_Tl_Ech_M) + ' ' +'('+str(td.To_Ech_M) +'%'+')', fontsize= 9, color = gb.Ech_Color)
        axKM.text(0.02, 0.75, gb.positif_label , fontsize=10, color = gb.Posi_Color )
        axKM.text(0.03, 0.66,  str(td.Max_Tl_Cas_Pos_M+ td.adj_Pos_M)+ ' ' +'('+str(td.To_Pos_M) +'%'+')', fontsize= 10, color = gb.Posi_Color)
        axKM.text(0.02, 0.57, gb.gueri_label , fontsize=10, color = gb.Gue_Color )
        axKM.text(0.03, 0.48,  str(td.Max_Tl_Gue_M + td.adj_Gue_M)+ '('+str(td.To_Gue_M) +'%'+')', fontsize=10, color = gb.Gue_Color)
        axKM.text(0.02, 0.39, gb.actif_label , fontsize=10, color = gb.Actif_Color )
        axKM.text(0.03, 0.30, str(td.df1.loc[td.df1.index.stop-1,"Actif"]+td.adj_inf_M)+ ' ' +'('+str(td.To_Actif_M) +'%'+')', fontsize=10, color =gb.Actif_Color)
        axKM.text(0.02, 0.21, gb.deces_label , fontsize=10, color = gb.Dec_Color )
        axKM.text(0.03, 0.12,  str(td.Max_Tl_Dec_M+ td.adj_Dec_M)+ ' ' +'('+str(td.To_Dec_M) +'%'+')', fontsize=10, color =gb.Dec_Color)
        axKM.set_xticks([])
        axKM.set_yticks([])
        plt.savefig('Tchad_Covid-19_Monthly_Outbreak.png')
        #figure.savefig('Evolution_Covid-19_TCHAD.png')
        plt.show()
def plot_Monthly_Evolution_Covid_19_Tchad_1():
        props = dict( boxstyle = 'round', facecolor = 'wheat', alpha = 0.5)
        kwargs1 = dict( ls='--', lw = .2 )
        kwargs2 = dict(fontsize = 9,  verticalalignment = 'top', bbox = props, color = gb.Actif_Color)
        kwargs3 = dict(ls='--', color='k',lw = 0.7)
        kwargs4= dict(fontsize=8, color = 'k')
        Decal_Y = .09
        figure = plt.figure(figsize=(6, 3.5))
        jr= td.month_number_vector

        axGM = figure.add_axes([0.13, 0.20, 0.68, 0.64]) # renvoie un objet axes
        axGM.set_title(' (GM)- '+ td.Title_Monthly)
        axGM.patch.set_color(gb.Fond_Color)
        axGM.set_ylim([-0.2,1.2])
        #axGM.set_xlim([-5,td.t_infty+4])
        axGM.set_ylabel( gb.nb_personne_label)
        axGM.set_xlabel( td.month_label)
        axGM.plot(td.month_number_vector, td.Actif_MN, label=gb.actif_label, color =gb.Actif_Color,ls='-', lw = .8)
        axGM.plot(td.month_number_vector, td.new_cas_MN, label = gb.positif_label ,color = gb.Posi_Color,lw=.8, ls = '-' )
        #axGM.plot(td.month_number_vector,td.Removed_MN , label= gb.removed_label , color = gb.Dec_Color, **kwargs1) 
        #axGM.plot(td.month_number_vector,td.Dec_MN , label= gb.deces_label , color = gb.Dec_Color, **kwargs1)
        axGM.plot([jr[2], jr[2]], [0, 223/td.Max_Actif_M],**kwargs3)
        axGM.text(1.5, -0.10, "20/05",**kwargs4)
        axGM.text(jr[2], 223/td.Max_Actif_M + Decal_Y, str(223), **kwargs2 )
        axGM.plot([jr[10], jr[10]], [0, 795/td.Max_Actif_M],**kwargs3)
        axGM.text(9.5, -0.10, "21/01",**kwargs4)
        axGM.text(jr[10], 795/td.Max_Actif_M + Decal_Y, str(795), **kwargs2 )
        axGM.plot([jr[17], jr[17]], [0, 9/td.Max_Actif_M],**kwargs3)
        axGM.text(15, -0.10, "21/08",**kwargs4)
        axGM.text(jr[17], 9/td.Max_Actif_M + Decal_Y, str(9), **kwargs2 )
        axGM.plot([jr[20], jr[20]], [0, 343/td.Max_Actif_M],**kwargs3)
        axGM.text(18, -0.10, "21/11",**kwargs4)
        axGM.text(jr[20], 343/td.Max_Actif_M + Decal_Y, str(343), **kwargs2 )
        axGM.plot([jr[22], jr[22]], [0, 799/td.Max_Actif_M],**kwargs3)
        axGM.text(21, -0.10, "22/01",**kwargs4)
        axGM.text(jr[22], 799/td.Max_Actif_M + Decal_Y, str(799), **kwargs2 )
        axGM.legend(framealpha = 0.02, loc = 2, prop={'size':8})
        axGM.grid()
        axKM = figure.add_axes([0.82, 0.20, 0.16, 0.64]) # renvoie un objet axes
        axKM.set_title('(KM)- '+ gb.totaux_label+'(%)')
        axKM.patch.set_color(gb.Fond_Color)
        axKM.text(0.02, 0.93, gb.ech_label , fontsize=10, color = gb.Ech_Color )
        axKM.text(0.03, 0.84,  str(td.Max_Tl_Ech_M) + ' ' +'('+str(td.To_Ech_M) +'%'+')', fontsize= 9, color = gb.Ech_Color)
        axKM.text(0.02, 0.75, gb.positif_label , fontsize=10, color = gb.Posi_Color )
        axKM.text(0.03, 0.66,  str(td.Max_Tl_Cas_Pos_M+ td.adj_Pos_M)+ ' ' +'('+str(td.To_Pos_M) +'%'+')', fontsize= 10, color = gb.Posi_Color)
        axKM.text(0.02, 0.57, gb.gueri_label , fontsize=10, color = gb.Gue_Color )
        axKM.text(0.03, 0.48,  str(td.Max_Tl_Gue_M + td.adj_Gue_M)+ '('+str(td.To_Gue_M) +'%'+')', fontsize=10, color = gb.Gue_Color)
        axKM.text(0.02, 0.39, gb.actif_label , fontsize=10, color = gb.Actif_Color )
        axKM.text(0.03, 0.30, str(td.df1.loc[td.df1.index.stop-1,"Actif"]+td.adj_inf_M)+ ' ' +'('+str(td.To_Actif_M) +'%'+')', fontsize=10, color =gb.Actif_Color)
        axKM.text(0.02, 0.21, gb.deces_label , fontsize=10, color = gb.Dec_Color )
        axKM.text(0.03, 0.12,  str(td.Max_Tl_Dec_M+ td.adj_Dec_M)+ ' ' +'('+str(td.To_Dec_M) +'%'+')', fontsize=10, color =gb.Dec_Color)
        axKM.set_xticks([])
        axKM.set_yticks([])
        plt.savefig('Tchad_Covid-19_Monthly_Outbreak_1.png')
        #figure.savefig('Evolution_Covid-19_TCHAD.png')
        plt.show()

def Evaluation_Aire_Vague_Senegal():
	delta = 0.1
	AV1 = np.trapz(sn.Actif_N[sn.LV1_I:sn.RV1_I] , sn.jr[sn.LV1_I:sn.RV1_I], dx=delta) # Aire vague 1
	AV2 = np.trapz(sn.Actif_N[sn.LV2_I:sn.RV2_I] , sn.jr[sn.LV2_I:sn.RV2_I], dx=delta)  # Aire vague 2
	AV3 = np.trapz(sn.Actif_N[sn.LV3_I:sn.RV3_I] , sn.jr[sn.LV3_I:sn.RV3_I], dx=delta)  # Aire vague 3
	AV4 = np.trapz(sn.Actif_N[sn.LV4_I:sn.RV4_I] , sn.jr[sn.LV4_I:sn.RV4_I], dx=delta)  # Aire vague 4
	Tl_A = np.trapz(sn.Actif_N , sn.jr, dx = delta)  	# Aire Totale
	To_Vague_1 = fn.To(AV1,Tl_A )
	To_V2 = fn.To(AV2,Tl_A)
	To_V3 = fn.To(AV3,Tl_A)
	To_V4 = fn.To(AV4,Tl_A)
	AV1= round( AV1, 2) ; AV2= round( AV2, 2); AV3= round( AV3, 2); AV4= round( AV4, 2)	
	Tl_A= round( Tl_A, 2) 
	print('AV1=', AV1,"("+str(To_Vague_1)+")" ,'AV2 =', AV2,"("+str(To_V2)+")", 'AV3 =' ,AV3,"("+str(To_V3)+")", 'AV4 =' ,AV4,"("+str(To_V4)+")", 'Tl_A = ', Tl_A )
	return   

def plot_all():
        plot_Evolution_Covid_19_Senegal()
        plot_Evolution_Covid_19_Tchad()
        plot_Per_Month()
        plot_FourierAn_Senegal()
        plot_FourierAn_Tchad()

