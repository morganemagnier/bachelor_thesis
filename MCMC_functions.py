#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jun 15 11:24:38 2023

@author: morganemagnier
"""


from random import*
import numpy as np

def fct_proposition(d,p_tag, espace,vol_cube):
        """
    Proposes a new candidate tag position based on the previous position and the search space.

    Parameters
    ----------
    d : object
        Unused parameter, kept for function signature compatibility.
    p_tag : list of numpy.ndarray
        List of previous tag positions.
    espace : list of tuples
        Boundaries of the search space for the x, y, z coordinates.
    vol_cube : float
        Factor controlling the step size of the proposal.

    Returns
    -------
    p_tag_cand : numpy.ndarray
        Proposed tag position within the defined search space.
    """
    p_tag_cand = np.zeros(3)
    p_tag_prec = p_tag[-1]
    p_tag_cand[0] = uniform(p_tag_prec[0]-(espace[0][1]-espace[0][0])/vol_cube,p_tag_prec[0]+(espace[0][1]-espace[0][0])/vol_cube)
    p_tag_cand[1] = uniform(p_tag_prec[1]-(espace[1][1]-espace[1][0])/vol_cube,p_tag_prec[1]+(espace[1][1]-espace[1][0])/vol_cube)
    p_tag_cand[2] = uniform(p_tag_prec[2]-(espace[2][1]-espace[2][0])/vol_cube,p_tag_prec[2]+(espace[2][1]-espace[2][0])/vol_cube)
    if espace[0][0] <= p_tag_cand[0] <= espace[0][1] and espace[1][0] <= p_tag_cand[1] <= espace[1][1] and espace[2][0] <= p_tag_cand[2] <= espace[2][1]:
        return p_tag_cand
    else : 
        return fct_proposition(d,p_tag, espace,vol_cube)

def fct_decision(vrai, Δvrai, corr_cand,corr_prec,σ):
        """
    Makes a decision on whether to accept or reject a candidate tag position based on its likelihood.

    Parameters
    ----------
    vrai : list
        List storing acceptance probabilities (likelihood) for past decisions.
    Δvrai: list
        List of likelihood ratios for candidate positions.
    corr_cand : float
        Correlation (or likelihood) of the candidate position.
    corr_prec : float
        Correlation (or likelihood) of the previous position.
    σ : float
        Standard deviation controlling the decision threshold.

    Returns
    -------
    int
        1 if the candidate position is accepted, 0 otherwise.
    """
        
    α = uniform(0,1)
    vrai_prec = np.exp(-corr_prec/(σ)) 
    vrai_cand = np.exp(-corr_cand/(σ))  
    Δvrai.append(np.exp(-(corr_cand-corr_prec)/σ)) ## si corr_prec - corr_cand  < 0 , alors exp(-(corr_prec - corr_cand)/σ) > 1 
    vrai.append(vrai_cand)
    if Δvrai[-1] > α : 
        return 1
    else : 
        return 0
