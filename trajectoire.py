#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jun 15 15:19:15 2023

@author: morganemagnier
"""

import numpy as np
from random import *

def generer_trajectoire(choix, espace, nb_mesures, x = 0, y = 0, z = 0, r = 0):
   
    p_drone = None

    x_start, x_end = espace[0]
    y_start, y_end = espace[1]
    z_start, z_end = espace[2]
             
    if choix == 'rectiligne_1D':
        
        x_drone = np.linspace(x_start+x, x_end-x, nb_mesures)
        y_drone = np.linspace(y_start+y, y_end-y, nb_mesures)#(y+(y_end-y_start)/2) * np.ones(nb_mesures)
        z_drone = np.linspace(z_start+z+1, z_end, nb_mesures)#(z+z_end) * np.ones(nb_mesures)
            
        p_drone = np.column_stack((x_drone, y_drone, z_drone))
            
    elif choix == 'rectiligne_2D':

        x_drone_1 = np.linspace(x_start+x, x_end-x, nb_mesures)
        y_drone_1 = np.zeros(nb_mesures)#(y+(y_end-y_start)/2) * np.ones(nb_mesures)
        z_drone_1 = (z+z_end) * np.ones(nb_mesures)
        
        x_drone_2 = np.zeros(nb_mesures)#(x+(x_end-x_start)/2) * np.ones(nb_mesures)
        y_drone_2 = np.linspace(y_start+y, y_end-y, nb_mesures)
        z_drone_2 = (z+z_end) * np.ones(nb_mesures)

        p_drone_1 = np.column_stack((x_drone_1, y_drone_1, z_drone_1))
        p_drone_2 = np.column_stack((x_drone_2, y_drone_2, z_drone_2))
        
        p_drone = np.concatenate([p_drone_1,p_drone_2])
            
    elif choix == 'rectiligne_3D':
        
        x_drone_1 = np.linspace(x_start+x, x_end-x, nb_mesures)
        y_drone_1 = np.zeros(nb_mesures)#(y+(y_end-y_start)/2) * np.ones(nb_mesures)
        z_drone_1 = (z+z_end) * np.ones(nb_mesures)
        
        x_drone_2 = np.zeros(nb_mesures)#(x+(x_end-x_start)/2) * np.ones(nb_mesures)
        y_drone_2 = np.linspace(y_start+y, y_end-y, nb_mesures)
        z_drone_2 = (z+z_end) * np.ones(nb_mesures)
        
        x_drone_3 = (x+(x_end-x_start)/2) * np.ones(nb_mesures)
        y_drone_3 = (y+(y_end-y_start)/2) * np.ones(nb_mesures)
        z_drone_3 = np.linspace(z_start+1+z, z_end-z, nb_mesures)

        p_drone_1 = np.column_stack((x_drone_1, y_drone_1, z_drone_1))
        p_drone_2 = np.column_stack((x_drone_2, y_drone_2, z_drone_2))
        p_drone_3 = np.column_stack((x_drone_3, y_drone_3, z_drone_3))
        
        p_drone = np.concatenate([p_drone_1,p_drone_2, p_drone_3])
    
    elif choix == 'circulaire':
        
        rayon = (x_end-x_start) * 2/3 + r
        z_center = 2 - z#z_end - z
        x_center = 0 + x#(x_end-x_start) / 2 + x
        y_center = 0 + y#(y_end-z_start) / 2 + y
        theta_vals = np.linspace(0, 2*np.pi, nb_mesures)
        x_drone = x_center + rayon * np.cos(theta_vals)
        y_drone = y_center + rayon * np.sin(theta_vals)
        z_drone = np.full(nb_mesures, z_center)
        
        p_drone = np.column_stack((x_drone, y_drone, z_drone))
        
    elif choix == 'cubique': 
        x_drone_1 = np.linspace(x_start+x, x_end-x, nb_mesures)
        x_drone_2 = (x_end-x) * np.ones(nb_mesures)
        x_drone_3 = np.linspace(x_start+x,x_end-x, nb_mesures)
        x_drone_4 = (x_start+x) * np.ones(nb_mesures)
        y_drone_1 = np.linspace(y_start+y, y_end-y, nb_mesures)
        y_drone_2 = (y_end-y) * np.ones(nb_mesures)
        y_drone_3 = np.linspace(y_start+y, y_end-y, nb_mesures)
        y_drone_4 = (y_start+y) * np.ones(nb_mesures)
        z_drone_1 = np.linspace((z_end*1/3)-z, z_end, nb_mesures)
        z_drone_2 = (z_end) * np.ones(nb_mesures)
        z_drone_3 = np.linspace(z_end, z_end*1/3-z, nb_mesures)
        z_drone_4 = (z_end*1/3-z) * np.ones(nb_mesures)
        ligne1_drone = np.array([x_drone_1,y_drone_4,z_drone_2]).T
        ligne2_drone = np.array([x_drone_2,y_drone_1,z_drone_2]).T                     
        ligne3_drone = np.array([x_drone_3,y_drone_2,z_drone_2]).T
        ligne4_drone = np.array([x_drone_4,y_drone_3,z_drone_2]).T
        ligne5_drone = np.array([x_drone_4,y_drone_4,z_drone_1]).T
        ligne6_drone = np.array([x_drone_2,y_drone_4,z_drone_1]).T
        ligne7_drone = np.array([x_drone_4,y_drone_2,z_drone_3]).T
        ligne8_drone = np.array([x_drone_2,y_drone_2,z_drone_3]).T                   
        ligne9_drone = np.array([x_drone_1,y_drone_4,z_drone_4]).T
        ligne10_drone = np.array([x_drone_2,y_drone_1,z_drone_4]).T                     
        ligne11_drone = np.array([x_drone_3,y_drone_2,z_drone_4]).T
        ligne12_drone = np.array([x_drone_4,y_drone_3,z_drone_4]).T
        p_drone = np.concatenate([ligne1_drone,ligne2_drone,ligne3_drone,ligne4_drone,ligne5_drone,ligne6_drone,ligne7_drone,ligne8_drone,ligne9_drone,ligne10_drone,ligne11_drone,ligne12_drone])
        
    elif choix == 's':
        
        x_vals = np.linspace(x_start + x, x_end - x, nb_mesures)
        y_vals = np.sin(2*x_vals) * (y_end - y_start) / 2 + (y_end + y_start) / 2
        z_vals = (z + z_end) * np.ones(nb_mesures)

        p_drone = np.column_stack((x_vals, y_vals, z_vals))
            
        
    elif choix == 'helico':
        rayon = (x_end-x_start) * 2/3 + r
        t_vals = np.linspace(0, 5 * np.pi, nb_mesures)
        x_vals = rayon * np.cos(t_vals) + (x_start + x_end) / 2
        y_vals = rayon * np.sin(t_vals) + (y_start + y_end) / 2
        z_vals = np.linspace(z_start +1 + z, z_end - z, nb_mesures)

        p_drone = np.column_stack((x_vals, y_vals, z_vals))
    
        
    elif choix == 'u_concave_xz':
        x_vals = np.linspace(x_start + x, x_end - x, nb_mesures)
        y_vals = (y + y_end) * np.ones(nb_mesures)
        z_vals = np.concatenate([np.linspace(z_start + z, z_end - z, nb_mesures // 2),
                                 np.linspace(z_end - z, z_start + z, nb_mesures // 2)])

        p_drone = np.column_stack((x_vals, y_vals, z_vals))
    
    
    return p_drone 



def CreationRandomMatrix (size_p_drone,min1,max1) :
    tableau = np.zeros((size_p_drone,3))
    for i in range (size_p_drone):
        for j in range (0,2) :
            tableau[i,j] = uniform(min1,max1)
    return tableau

    
