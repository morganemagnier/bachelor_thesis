#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jun 15 11:24:58 2023

@author: morganemagnier
"""

from MCMC_functions import *
import numpy as np
from modele_mesures_tag_RFID_functions import *

def simulating_analyting (nb_tirages, y_tag, T_0, p_drone, λ, espace, para_vol_cube, max_cand): 

        """
    Algorithm  using the simulated annealing principle & MCMC methods to estimate the position of a tag using observed measurements.
    
    Parameters
    ----------
    nb_tirages : int
        Maximum number of iterations.
    y_tag : array-like
        Phase measurements related to the tag's position. 
    T_0 : float
        Initial temperature for simulated annealing.
    p_drone : array-like
        Drone's positions.
    λ : float
        Signal wavelength.
    espace : list of tuples
        Search space bounds for x, y, z coordinates.
    para_vol_cube : float
        Scaling parameter for search volume.
    max_cand : int
        Max consecutive rejected candidates for convergence.

    Returns
    -------
    T : list
        Temperatures over iterations.
    p_tag : numpy.ndarray
        Proposed tag positions at each observations.
    corr : numpy.ndarray
        Correlations for each position.
    p_tag_trouvee : numpy.ndarray
        Optimal tag position.
    Δvrai, vrai : list
        Likelihood values calculated and used in decision criteria.
    vol_cube : list
        Search volume at each iteration.
    """
        
    p_tag_0 = [uniform(espace[0][0],espace[0][1]),uniform(espace[1][0],espace[1][1]),uniform(espace[2][0],espace[2][1])] 

    p_tag = []
    corr = []
    p_tag.append(p_tag_0)
    corr.append(fct_densite_phase_tag_position_tag(y_tag, p_tag[-1], p_drone, λ))
    T = []
    Δvrai = []
    vrai = []
    vol_cube = []
    T.append(T_0)
    vol_cube.append(1)
    
    nbe_cand_rejete = 0
    i = 0 
    nb_increment = 0
    
    while i < nb_tirages and nbe_cand_rejete < max_cand:   
        
        p_tag_cand = fct_proposition(corr[-1],p_tag, espace,vol_cube[-1])
        corr_cand = fct_densite_phase_tag_position_tag(y_tag, p_tag_cand, p_drone, λ)
        
        if fct_decision(vrai, Δvrai, corr_cand, corr[-1],T[-1]) == 1: 
            
            nb_increment += 1
            p_tag.append(p_tag_cand)
            corr.append(corr_cand)
            T.append(0.99*T[-1])
            nbe_cand_rejete = 0
            vol_cube.append(para_vol_cube*np.log((nb_increment+1)))

        else : 
            nbe_cand_rejete += 1
        
        i += 1
    
    
    print('nombre de tirages effectué avant convergence: {} (critère de convergence : + de {} candidat rejeté à la suite maximum)\n'.format(i,max_cand))
    print('température critique : ', T[-1])
    
    p_tag = np.array(p_tag)
    corr = np.array(corr)
    p_tag_trouvee = np.reshape(p_tag[np.where(corr == corr.min())],(3))
    
    return T, p_tag, corr, p_tag_trouvee, Δvrai, vrai, vol_cube
