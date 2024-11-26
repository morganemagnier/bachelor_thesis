#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jun 15 11:25:21 2023

@author: morganemagnier
"""
from MCMC_functions import *
from sympy import Matrix
import numpy as np
from modele_mesures_tag_RFID_functions import *

def metropolis_hasting_t_constante (nb_tirages,y_tag, p_drone, λ, p_tag_trouvee_SA, espace, σ, vol_cube_MCMC):
    """
    Metropolis-Hastings algorithm to caracterize the cost function. 

    Parameters
    ----------
    nb_tirages : int
        Maximum number of iterations.
    y_tag : array-like
        Observed measurements related to the tag's position.
    p_drone : array-like
        Drone's position.
    λ : float
        Signal wavelength.
    p_tag_trouvee_SA : array-like
        Initial tag position from simulated annealing.
    espace : list of tuples
        Search space bounds for x, y, z coordinates.
    σ : float
        Standard deviation for acceptance probability.
    vol_cube_MCMC : float
        Search volume for the MCMC process.

    Returns
    -------
    p_tag_fine : numpy.ndarray
        Proposed tag positions.
    p_tag_trouvee_MCMC : numpy.ndarray
        Refined tag position with the highest correlation.
    corr_fine : numpy.ndarray
        Correlation values for each position sample.
    Δvrai, vrai : list
        Likelihood values calculated and used in decision criteria.
    """
    
    p_tag_fine = []
    corr_fine = []
    Δvrai_fine = []
    vrai_fine = []
    p_tag_fine.append(p_tag_trouvee_SA)
    corr_fine.append(fct_densite_phase_tag_position_tag(y_tag, p_tag_fine[-1], p_drone, λ))

    i = 0 
    while i<nb_tirages:  
        
        p_tag_cand = fct_proposition(corr_fine[-1], p_tag_fine, espace, vol_cube_MCMC)
        corr_cand = fct_densite_phase_tag_position_tag(y_tag, p_tag_cand, p_drone, λ)
        
        if fct_decision(vrai_fine, Δvrai_fine, corr_cand, corr_fine[-1],σ) == 1: 
            
            p_tag_fine.append(p_tag_cand)
            corr_fine.append(corr_cand)
            
        i += 1
    
    p_tag_fine = np.array(p_tag_fine)
    corr_fine = np.array(corr_fine)
    
    p_tag_trouvee_MCMC = p_tag_fine[np.where(corr_fine == corr_fine.min())][0]

    return p_tag_fine, p_tag_trouvee_MCMC, corr_fine, Δvrai_fine, vrai_fine
