#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jun 20 15:05:14 2023

@author: morganemagnier
"""

import numpy as np

def mat_cov(X):
        """
    Calculates the covariance matrix of a dataset and performs eigenvalue decomposition.

    Parameters
    ----------
    X : numpy.ndarray
        A 2D array where each row represents an observation and each column represents a feature.

    Returns
    -------
    valp : numpy.ndarray
        The eigenvalues of the covariance matrix.
    vectp : numpy.ndarray
        The eigenvectors of the covariance matrix.
    
    Prints
    -------
    - Covariance matrix of the dataset.
    - Eigenvalues and eigenvectors.
    """
        
    #X_centered = X - np.mean(X, axis=0)
    V = np.cov(X.T, rowvar = 'false', bias = 'true')
    valp, vectp = np.linalg.eig(V)
    print('Μatrice de covariance autour de la solution \n', V)
    print('Valeurs propres \n', valp)
    print('Vecteur propres de la matrice de covariance \n', vectp)
    return valp, vectp

