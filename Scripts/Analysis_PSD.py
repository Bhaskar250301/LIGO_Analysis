"""
LIGO GW150914 Analysis Pipeline
--------------------------------
Author: [BHASKAR CHATTERJEE]
Date: Feb 2026

Description:
    This script characterizes the sensitivity of the LIGO Hanford (H1) detector 
    during the O1 observation run (GW150914 event).

    It performs the following spectral analysis:
    1. Loads raw strain data (HDF5 format, 4096 Hz sampling).
    2. Computes the Power Spectral Density (PSD) using Welch's Method 
       (4-second Hanning windows with 50% overlap).
    3. Converts to Amplitude Spectral Density (ASD) [strain/rtHz] to visualize 
       the detector noise floor.
    4. Identifies key spectral features:
       - Seismic Noise Wall (< 20 Hz)
       - 60 Hz Power Mains Harmonics
       - 500 Hz Violin Modes (Suspension thermal noise)
"""



import os
import glob
import h5py
import matplotlib.ticker as ticker
from gwpy.timeseries import TimeSeries

# Defining the directories for input data and output results
Data_dir= '/home/bhaskar/astro-gw/LIGO_project/PSD_Ligo/Data'
Out_Data= '/home/bhaskar/astro-gw/LIGO_project/PSD_Ligo/Results'

files=glob.glob(os.path.join(Data_dir,'*.hdf5'))
if not files:
    print('no files found')
else:
    print(f'files found:{len(files)}')
for fpath in files:
    fname=os.path.basename(fpath)
    print(f'Processing {fname}...')
    try:
        # Loading the time series data from the HDF5 file using h5py and creating a TimeSeries object
        with h5py.File(fpath,'r')as f:
            data=f['strain/Strain'][:]
            t0=f['strain/Strain'].attrs['Xstart']
            dt=f['strain/Strain'].attrs['Xspacing']
            ts=TimeSeries(data,t0=t0,dt=dt)
        
        asd=ts.asd(fftlength=4,overlap=2,window='hann')
       #Plotting the ASD on a log-log scale and annotating features like power lines and violin modes
        plot=asd.plot(figsize=(10,6))
        ax=plot.gca()
        ax.set_xscale('log')
        ax.set_yscale('log')
        ax.set_xlim(10,1400)
        ax.set_ylim(1e-24,1e-18)
        ax.set_xlabel('Frequency (Hz)')
        ax.set_ylabel('ASD (1/$\sqrt{Hz}$)')
        ax.set_title(f'{fname} Noise Strain(GW150914)')
        ax.grid(True, which='both', ls='--', lw=0.5, alpha=0.7)
        ax.set_xticks([10, 30, 60, 100, 300, 600, 1000])
        ax.xaxis.set_major_formatter(ticker.ScalarFormatter())
        ax.annotate('60Hz power lines',xy=(60,2e-22),xytext=(80,1e-21),
            arrowprops=dict(facecolor='black', shrink=0.05))
        ax.annotate('Violin Modes', xy=(500, 5e-21), xytext=(600, 5e-20),
            arrowprops=dict(facecolor='black', shrink=0.05))
        save_path=os.path.join(Out_Data,fname.replace('hdf5','_ASD.png'))
        plot.save(save_path)
        plot.show()
        plot.close()
    except Exception as e:
        print(f'Error : {e} for file {fpath}')
print('completed')