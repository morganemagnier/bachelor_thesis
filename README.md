# README

## Project Overview

This repository contains various folders and scripts related to the Bachelor Thesis **"Implementation of a Markov Chain Monte Carlo algorithm for localization using Synthetic Aperture Radar (SAR) Radio Frequency IDentification techniques for landslide monitoring in the Alps."** Below is a brief description of each folder:

## Files Description

**caracterisation_tache_solution.py**  
Metropolis-Hastings algorithm to characterize the cost function.

**data_processing_manip_07_06_2023.ipynb**  
Data processing notebook example using the `real_data_treatment_functions.py` file from a measurement made.

**erreur_functions.py**  
This file contains a function to analyze the shape of the cost function (Error task), examining how concentrated or spread out the optimization point is by calculating the covariance matrix around it.

**main_MCMC_real_data.ipynb**  
Uses different algorithms (`simulated_annealing.py`, `caracterisation_tache_solution.py`) on real data (after preprocessing).

**main_MCMC_simu.ipynb**  
Uses different algorithms (`simulated_annealing.py`, `caracterisation_tache_solution.py`) on simulated data using `modele_mesures_tag_RFID_functions.py` and `trajectoire.py` to test the impact of different trajectories and the noise on the positions of the trajectories.

**MCMC_functions.py**  
This file contains MCMC functions: the transition function (Proposition function) for generating candidate positions and the decision criteria for accepting or rejecting candidates based on likelihood.

**modele_mesures_tag_RFID_functions.py**  
RFID measurement model (Physical link between tag-probe distance and the signal's phase received by the probe) & cost function to optimize.

**real_data_treatment_functions.py**  
Utility data processing functions.

**simulated_annealing.py**  
Algorithm using the simulated annealing principle & MCMC methods to estimate the position of a tag using observed measurements.

**temperature_parameter_test_MCMC.ipynb**  
Uses different algorithms (`simulated_annealing.py`, `caracterisation_tache_solution.py`) and measures the impact of the temperature parameter on the solution.

**trajectoire.py**  
Functions to generate drone trajectories, with a noise generator.

---

## How to Use

