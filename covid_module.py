#! /usr/bin/env python
# -*- coding: utf-8 -*-
# -------------------------------------------------
# -  (c) Yaya Youssouf  y.youssouf.47@gmail.com
#  Created : 08/12/2021
#  Last update: 08/12/2021
# -------------------------------------------------
# -------------------------------------------------

import numpy as np
import pandas as pd
import datetime as dt
from statistics import mean, median, stdev

# Choisir la lettre "f" pour le français et "a" pour l'anglais
Mode = "f"


class Global_Variable(object):
    def __init__(self):
        self.Fond_Color = 'lightyellow'
        self.Moi_encours = 'Octobre'
        self.Ech_Color = 'blue'
        self.Posi_Color = 'DarkOrange'
        self.Gue_Color = 'DarkGreen'
        self.Actif_Color = 'Red'
        self.Con_Color = 'DarkViolet'
        self.Com_Color = 'k'
        self.Dec_Color = 'Magenta'
        self.Imp_Color = 'Olive'
        self.date = dt.datetime.now()
        self.Mode = Mode
        if self.Mode == "a":
            self.Moi = ['Jan', 'Feb', 'March', 'April', 'May', 'June', 'July', 'August', 'Sept', 'Oct', 'Nov', 'Dec']
            self.Title_cumul = 'cumul of Cases ';
            self.nb_personne_label = " Density";
            self.proba_label = " Probability "
            self.moy_label = " Mean ";
            self.actif_label = " Active";
            self.positif_label = " Infected ";
            self.grave_label = " Severe "
            self.taux_positif_label = "Infection rate";
            self.taux_gueris_label = " Recovery rate ";
            self.removed_label = " Removed "
            self.Title_2 = " 7 last days ";
            self.ech_label = " Samples";
            self.gueri_label = " Recovered ";
            self.com_label = "Untraceable "
            self.con_label = "Contact";
            self.importe_label = " Imported ";
            self.deces_label = " Death ";
            self.vaccine_label = " Vaccinated "
            self.totaux_label = "Total ";
            self.jours = " days ";
            self.frequence_label = "Frequency  ";
            self.susep_label = "Susceptibles "
            self.vague1_label = " 1st Outbreak";
            self.vague2_label = "2nd Outbreak";
            self.vague3_label = "3rd Outbreak"
            self.cumul_label = " Cumulated number ";
            self.Title_Fit = "Curves Fitting through FFT "
            self.Title_Amplitude_Treshold = "Amplitude Treshold"
        else:
            self.Moi = ['Jan', 'Fev', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Sept', 'Oct', 'Nov', 'Dec']
            self.Title_cumul = 'cumul des Cas ';
            self.nb_personne_label = " Densité de Personne";
            self.proba_label = " Probabilité "
            self.moy_label = " Moyenne ";
            self.actif_label = " Actif";
            self.positif_label = " Positif";
            self.grave_label = " Grave "
            self.taux_positif_label = "Taux d'Infection ";
            self.taux_gueris_label = " Taux de Guéison ";
            self.removed_label = " Removed "
            self.Title_2 = " 7 derniers jours ";
            self.ech_label = " Echantillons ";
            self.gueri_label = " Guéris  ";
            self.com_label = "Communautaire "
            self.con_label = "Contact";
            self.importe_label = " Importé ";
            self.deces_label = " Décès ";
            self.vaccine_label = " Vaccinés "
            self.totaux_label = "Totaux ";
            self.jours = " jours ";
            self.frequence_label = "Fréquences ";
            self.susep_label = "Susceptibles "
            self.vague1_label = " 1ère Vague";
            self.vague2_label = "2ème Vague ";
            self.vague3_label = "3ème Vague "
            self.cumul_label = " Nombre Cumulée ";
            self.Title_Fit = " Interpolation des Courbes par FFT "
            self.Title_Amplitude_Treshold = "Seuil d'Amplitude"


class Fonction(object):
    def __init__(self):
        """ Condition de Normalization si 0 Normalize Max sinon Normalize Max et Centré"""
        self.condition_normalize = 0
        if (self.condition_normalize == 0):
            self.name_fig_Evolution = "Covid_19_Outebreak.png"
        else:
            self.name_fig_Evolution = "Covid_19_Outebreak_Centred.png"

    def Nmz_Max(self, x):
        """Normalize a vector"""
        self.x = x
        if (self.condition_normalize == 0):
            y = self.x / np.max(self.x)
        else:

            y = (x - mean(x)) / stdev(x)
        return y

    def To(self, x, y):
        self.x = x;
        self.y = y
        To = self.x * 100 / self.y
        To = round(To, 2)
        return To

    def Update_Data_Senegal_Csv(self, D_Debut, D_fin, Ech, Posi, Imp, Con, Com, Gue, Grave, Dec, Vac):
        """ D_Debut et D_fin format '20200305' """
        [self.D_Debut, self.D_fin, self.Ech, self.Posi, self.Imp, self.Con, self.Com, self.Gue, self.Grave, self.Dec,
         self.Vac] = [D_Debut, D_fin, Ech, Posi, Imp, Con, Com, Gue, Grave, Dec, Vac]
        self.date_plage = pd.date_range(self.D_Debut, self.D_fin)
        nd = len(self.date_plage);
        print(nd)
        df = pd.read_csv("Senegal_Covid_19_Time_Series_Data.csv", header=None)
        Data = {"Date": self.date_plage, "Echantillons": self.Ech, "Positifs": self.Posi, "Importes": self.Imp,
                " Contacts": self.Con, "Communautaire": self.Com, "Gueris": self.Gue, "Graves": self.Grave,
                "Deces": self.Dec, "Vaccines": self.Vac}
        if (nd == 1):
            Ind = [df.index.stop - 1]
            print('index.stop = ', df.index.stop, 'index.start = ', df.index.start)
        else:
            Ind = pd.RangeIndex(start=df.index.stop + 1, stop=df.index.stop + nd + 1, step=1) - 2

        df1 = pd.DataFrame(Data, index=Ind)
        df1.to_csv("Senegal_Covid_19_Time_Series_Data.csv", mode='a', header=False)
        return None

    def Create_Data_Tchad_Csv(self, D_Debut, D_fin, Ech, Posi, Gue, Dec):
        [self.D_Debut, self.D_fin, self.Ech, self.Posi, self.Gue, self.Dec] = [D_Debut, D_fin, Ech, Posi, Gue, Dec]
        dates_20_21 = pd.date_range(self.D_Debut, self.D_fin)
        Data = {"Date": dates_20_21, "Echantillons": Ech, "Positifs": Posi, "Gueris": Gue, "Deces": Dec}
        df1 = df = pd.DataFrame(Data)
        df1.to_csv("Tchad_Covid_19_Time_Series_Data.csv")
        return df1.head()

    def Update_Data_Tchad_Csv(self, D_Debut, D_fin, Ech, Posi, Gue, Dec):
        """ D_Debut et D_fin format '20200305' """
        [self.D_Debut, self.D_fin, self.Ech, self.Posi, self.Gue, self.Dec] = [D_Debut, D_fin, Ech, Posi, Gue, Dec]
        self.date_plage = pd.date_range(self.D_Debut, self.D_fin)
        nd = len(self.date_plage);
        print(nd)
        df = pd.read_csv("Tchad_Covid_19_Time_Series_Data.csv", header=None)
        Data = {"Date": self.date_plage, "Echantillons": self.Ech, "Positifs": self.Posi, "Gueris": self.Gue,
                "Deces": self.Dec}
        if (nd == 1):
            Ind = [df.index.stop - 1]
            print('index.stop = ', df.index.stop, 'index.start = ', df.index.start)
        else:
            Ind = pd.RangeIndex(start=df.index.stop + 1, stop=df.index.stop + nd + 1, step=1) - 2

        df1 = pd.DataFrame(Data, index=Ind);
        df1.to_csv("Tchad_Covid_19_Time_Series_Data.csv", mode='a', header=False)
        return None

    def per_Month(self, df, Var='Actif'):
        df['Date'] = pd.to_datetime(df['Date'])  # Pour mettre les dates au format date time
        Jan = df['Date'].dt.month == 1  # Pour extraire les ligne contenat janvier
        Fev = df['Date'].dt.month == 2;
        Mars = df['Date'].dt.month == 3;
        Avril = df['Date'].dt.month == 4;
        Mai = df['Date'].dt.month == 5
        Juin = df['Date'].dt.month == 6;
        Juillet = df['Date'].dt.month == 7;
        Aout = df['Date'].dt.month == 8;
        Sept = df['Date'].dt.month == 9
        Oct = df['Date'].dt.month == 10;
        Nov = df['Date'].dt.month == 11;
        Dec = df['Date'].dt.month == 12
        Ma_Jan, Stda_Jan = df.loc[Jan, Var].mean(), df.loc[Jan, Var].std()  # Moyenne des actifs en Janvie
        Ma_Fev, Stda_Fev = df.loc[Fev, Var].mean(), df.loc[Fev, Var].std()
        Ma_Mars, Stda_Mars = df.loc[Mars, Var].mean(), df.loc[Mars, Var].std()
        Ma_Avril, Stda_Avril = df.loc[Avril, Var].mean(), df.loc[Avril, Var].std()
        Ma_Mai, Stda_Mai = df.loc[Mai, Var].mean(), df.loc[Mai, Var].std()
        Ma_Juin, Stda_Juin = df.loc[Juin, Var].mean(), df.loc[Juin, Var].std()
        Ma_Juillet, Stda_Juillet = df.loc[Juillet, Var].mean(), df.loc[Juillet, Var].std()
        Ma_Aout, Stda_Aout = df.loc[Aout, Var].mean(), df.loc[Aout, Var].std()
        Ma_Sept, Stda_Sept = df.loc[Sept, Var].mean(), df.loc[Sept, Var].std()
        Ma_Oct, Stda_Oct = df.loc[Oct, Var].mean(), df.loc[Oct, Var].std()
        Ma_Nov, Stda_Nov = df.loc[Nov, Var].mean(), df.loc[Nov, Var].std()
        Ma_Dec, Stda_Dec = df.loc[Dec, Var].mean(), df.loc[Dec, Var].std()

        Moy_per_Moi = [Ma_Jan, Ma_Fev, Ma_Mars, Ma_Avril, Ma_Mai, Ma_Juin, Ma_Juillet, Ma_Aout, Ma_Sept, Ma_Oct, Ma_Nov,
                       Ma_Dec]
        Std_per_Moi = [Stda_Jan, Stda_Fev, Stda_Mars, Stda_Avril, Stda_Mai, Stda_Juin, Stda_Juillet, Stda_Aout,
                       Stda_Sept,
                       Stda_Oct, Stda_Nov, Stda_Dec]
        return Moy_per_Moi, Std_per_Moi

    def Fourier_Filter(self, Ft, delta, N):
        TF_z = np.fft.fft(Ft)
        Freq = np.fft.fftfreq(N, d=1)
        Mask = Freq > 0
        Module_TF_z = np.real(TF_z * np.conjugate(TF_z));
        Module_Ref = np.mean(Module_TF_z)  # Module reference
        # PSD = (1/N)* Module_TF_z # Power spectral density ;
        PSD = 20 * np.log10(Module_TF_z / Module_Ref)
        PSD_N = self.Nmz_Max(PSD)  # Power spectral density Normalized
        Indices_Ft = PSD_N > delta  # Filtre les indices avec une faible amplitude
        Clean_PSD_N = PSD_N * Indices_Ft  # Amplitude filtré
        Filt_TF_z = TF_z * Indices_Ft  # TF  Actif filtré
        Filt_Ft_N = np.fft.ifft(Filt_TF_z)  # Original  Actif filtré
        Filt_Ft_N = np.real(Filt_Ft_N)
        return [Freq, PSD_N, Filt_Ft_N, Mask]

    def normalize_Vector(self, x, y):
        self.x = x
        self.y = y
        Norme = np.sqrt((self.x) ** 2 + (self.y) ** 2)
        x_norm = self.x / Norme
        y_norm = self.y / Norme
        return [x_norm, y_norm]

    def convert_french_date(self, String):
        """ String should be of form " 2020/03/19" and Return date in format '19/03/20' """
        Ns = String.split('/');
        Ns[0] = Ns[0][-2:]
        return str(Ns[2]) + '/' + str(Ns[1]) + '/' + str(Ns[0])

    def convert_english_date(self, String):
        """ String should be of form " 2020/03/19" and Return date in format '20/03/19' """
        Ns = String.split('/');
        Ns[0] = Ns[0][-2:]
        return str(Ns[0]) + '/' + str(Ns[1]) + '/' + str(Ns[2])
