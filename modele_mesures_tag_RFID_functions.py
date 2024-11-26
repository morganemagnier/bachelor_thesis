#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jun 15 11:24:35 2023

@author: morganemagnier
"""

import numpy as np 

def distance_euclidienne_vecteur(p_drone_vect, p_tag): #Distance euclidienne au carré
    return np.sqrt((p_drone_vect[0]-p_tag[0])**2+(p_drone_vect[1]-p_tag[1])**2+(p_drone_vect[2]-p_tag[2])**2)

def distance_rn(p_drone, p_tag): 
    r = np.zeros(np.shape(p_drone)[0])
    for n in range (np.shape(p_drone)[0]):
        r[n] = distance_euclidienne_vecteur(p_drone[n],p_tag)
    return r

def phase_relative (p_drone, p_tag, λ): 
    r = distance_rn(p_drone, p_tag)
    phi = np.zeros(np.shape(p_drone)[0])
    Δphi = np.zeros(np.shape(p_drone)[0])
    for n in range (np.shape(p_drone)[0]): 
        phi[n] = 4*np.pi*r[n]/λ 
        Δphi[n] = (-phi[n])%np.pi
    return Δphi

def vecteur_de_sn(p_tag,p_drone, λ): #Retourne un vecteur de signaux recus normalisé par le premier signal
    Δphi = phase_relative (p_drone, p_tag, λ)
    delta_s = np.zeros(np.shape(p_drone)[0], dtype = np.complex_)
    for n in range (np.shape(p_drone)[0]): 
        delta_s[n] = np.exp(2j*Δphi[n])
    return delta_s

def fct_densite_phase_tag_position_tag(y_tag,p_tag,p_drone, λ):
    a_tag = vecteur_de_sn(p_tag,p_drone, λ)
    #corr = np.linalg.norm(np.correlate(a_tag,y_tag))/(np.linalg.norm(a_tag)*np.linalg.norm(y_tag))
    corr = np.linalg.norm(np.corrcoef(a_tag,y_tag)[0,1])   
    #corr = np.linalg.norm(np.correlate(a_tag,y_tag))
    return 1-corr
