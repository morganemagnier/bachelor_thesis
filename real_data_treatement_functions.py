#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jun 15 14:04:16 2023

@author: morganemagnier
"""

import pandas as pd
from bokeh.plotting import figure, show
from bokeh.io import output_notebook
import matplotlib.pyplot as plt
import numpy as np
from pyproj import *

def affichage_data_brutes(data, c = 'circle'): 
    output_notebook()
    fig = figure(title='RFID or GPS Mesures', x_axis_type="datetime")
    if c == 'circle' :
        fig.circle(data.index, data, color="navy", alpha=0.1)
    if c =='line': 
        fig.line(data.index, data, color="navy", alpha=0.1)
    show(fig)

def reechantillonage(data, dico,nb_figure = 1):
    mesures = pd.DataFrame(columns=dico.keys())
    for index, date_range in dico.items(): #pour parcourir le dico 
        start_date, end_date = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
        filtered_data = data[(data.index >= start_date) & (data.index <= end_date)]
        plt.figure(nb_figure)
        plt.plot(filtered_data, '.')
        median_value = np.median(filtered_data.values)
        mesures[index] = [median_value]
    return np.array(mesures)

def recuperation_data_rfid(data, dico, nb_figure = 1): 
    
    mesures_RFID = reechantillonage(data, dico,nb_figure)
    
    mesures_RFID = mesures_RFID.reshape((len(mesures_RFID.T)))
    
    y_tag = np.zeros(len(mesures_RFID.T), dtype = np.complex_)

    for i in range (len(mesures_RFID)): 
        y_tag[i] = np.exp(2j*mesures_RFID[i]) 
    
    return y_tag

def recuperation_data_trajectoire(data_drone,offset): 
      
    p_drone = data_drone + offset #- np.mean(data_drone + offset, axis = 0)
    #p_drone = np.array(p_drone)
        
    return p_drone

def reechantillonage_gps(data, dico):
    mesures_gps_Lat = pd.DataFrame(columns=dico.keys())
    mesures_gps_Lon = pd.DataFrame(columns=dico.keys())
    mesures_gps_Alt = pd.DataFrame(columns=dico.keys())
    
    plt.figure(11), plt.xlabel('temps'), plt.ylabel('Lat')
    plt.figure(12), plt.xlabel('temps'), plt.ylabel('Lon')
    plt.figure(13), plt.xlabel('temps'), plt.ylabel('Alt')
    for index, date_range in dico.items():
        start_date, end_date = date_range[0], date_range[1]
        group = data[(data.index >= start_date) & (data.index <= end_date)]
        group = group.set_index(pd.to_datetime(group.index))
        plt.figure(11)
        plt.plot(group['Lat'], '.')
        plt.figure(12)
        plt.plot(group['Lon'], '.')
        plt.figure(13)
        plt.plot(group['Alt'], '.')
        mean_value_gps_Lat = np.median(group['Lat'].values)
        mean_value_gps_Lon = np.median(group['Lon'].values)
        mean_value_gps_Alt = np.median(group['Alt'].values)
        mesures_gps_Lat.loc[:, index] = [mean_value_gps_Lat]
        mesures_gps_Lon.loc[:, index] = [mean_value_gps_Lon]
        mesures_gps_Alt.loc[:, index] = [mean_value_gps_Alt]
    
    mesures_gps = pd.concat([mesures_gps_Lat, mesures_gps_Lon, mesures_gps_Alt])
        
    return mesures_gps

def convert_alt_lat_lon_to_xyz(mesures_gps): 
    
    mesures_gps_xyz = pd.DataFrame(index=mesures_gps.columns, columns=['X', 'Y', 'Z'])
    
    for index, mesure in mesures_gps.iteritems():
        mesure = np.array(mesure)
        lat, lon, alt = mesure[0], mesure[1], mesure[2]
        x, y, z = geo_to_utm31(lat, lon, alt)
        mesures_gps_xyz.loc[index, :] = [x, y, z]
    
    return mesures_gps_xyz

def geo_to_utm31(lat, lon,alt,radians=False):
    from pyproj import Transformer
    trans = Transformer.from_crs("epsg:4326","epsg:32631")
    x, y, z = trans.transform(lat, lon, alt, radians=radians)
    return x,y,z

def geo_to_utm31_series(lat,lon,alt,radians=False):
    x,y,z = geo_to_utm31(lat.values,lon.values,alt.values,radians=radians)
    position = pd.DataFrame([x,y,z]).T
    position.columns=['East','North','Altitude']
    position.index=lat.index
    return position

def L93_to_utm31(lat,lon,alt):
    from pyproj import Transformer
    
    trans = Transformer.from_crs("epsg:2154","epsg:32631")
    x, y, z = trans.transform(lat, lon, alt, radians=False)
    
    return x,y,z

def L93_to_utm31_series(lat,lon,alt):
    x,y,z = L93_to_utm31(lat.values,lon.values,alt.values)
    position = pd.DataFrame([x,y,z]).T
    position.columns=['East','North','Altitude']
    position.index=lat.index
    return position

def rotation(data_gps, data_tacheo) : 
   
    data_gps_plan = data_gps[:,0:2]
    data_tacheo_plan = data_tacheo[:,0:2]
    
    V_gps = np.cov(data_gps_plan.T, rowvar = 'false', bias = 'true')
    valp_gps, vectp_gps = np.linalg.eig(V_gps)
    
    V_t = np.cov(data_tacheo_plan.T, rowvar = 'false', bias = 'true')
    valp_t, vectp_t = np.linalg.eig(V_t)
    
    vect_princ_gps = vectp_gps[np.where(valp_gps.max()),:]
    vect_princ_t = vectp_t[np.where(valp_t.max()),:]
    
    vect_princ_gps = vect_princ_gps.flatten()
    vect_princ_t = vect_princ_t.flatten()
    angle_rotation = np.arccos(np.dot(vect_princ_gps, vect_princ_t))
    
    c = np.cos(angle_rotation+np.pi/2)
    
    s = np.sin(angle_rotation+np.pi/2)
    
    rotation_matrice = -np.array([[c,-s],[s,c]])
        
    data_gps_plan_rot = np.dot(rotation_matrice, data_gps_plan.T).T
    
    data_gps_rot = np.array([data_gps_plan_rot[:,0],data_gps_plan_rot[:,1], data_gps[:,2]]).T

    fig = plt.figure(31)
    ax = fig.add_subplot(111, projection='3d')
    ax.plot(data_tacheo[:, 0], data_tacheo[:, 1], data_tacheo[:, 2], '.', label='tacheo')
    ax.plot(data_gps_rot[:,0],data_gps_rot[:,1],data_gps_rot[:,2],'.', label = 'gps rot')
    ax.plot(data_gps[:,0],data_gps[:,1],data_gps[:,2], '.', label = 'gps centré')
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.legend()
    plt.show()
    
    fig2 = plt.figure(32)
    ax = fig2.add_subplot()
    ax.plot(data_tacheo[:, 0], data_tacheo[:, 1], '.', label='tacheo')
    ax.plot(data_gps_rot[:,0],data_gps_rot[:,1],'.', label = 'gps rot')
    ax.plot(data_gps[:,0],data_gps[:,1], '.', label = 'gps centré')
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.legend()
    plt.show()
         
    fig3 = plt.figure(33)
    ax = fig3.add_subplot()
    ax.plot(data_tacheo[:, 0], data_tacheo[:, 2], '.', label='tacheo')
    ax.plot(data_gps_rot[:,0],data_gps_rot[:,2],'.', label = 'gps rot')
    ax.plot(data_gps[:,0],data_gps[:,2], '.', label = 'gps centré')
    ax.set_xlabel('X')
    ax.set_ylabel('Z')
    ax.set_ylim([-1,1])
    ax.legend()
    plt.show()
    
    return data_gps_rot

def recuperation_data_GPS(data_tacheo, data_gps, dico_time_gps): 

    data_tacheo_centered = data_tacheo - np.mean(data_tacheo, axis = 0)
    mesures_gps = reechantillonage_gps(data_gps, dico_time_gps)
    mesures_gps_xyz = convert_alt_lat_lon_to_xyz(mesures_gps)
    
    mesures_gps_xyz = np.array(mesures_gps_xyz, dtype = 'float')

    mesures_gps_xyz_centered = mesures_gps_xyz - np.mean(mesures_gps_xyz, axis = 0)
    
    mesures_gps_xyz_rot = rotation(mesures_gps_xyz_centered, data_tacheo_centered)
    
    p_drone = mesures_gps_xyz_rot + np.mean(data_tacheo, axis = 0)
    
    return p_drone



