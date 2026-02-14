"""
LIGO GW150914 Analysis Pipeline
--------------------------------
Author: [BHASKAR CHATTERJEE]
Date: Feb 2026

Description:
    This script loads raw LIGO HDF5 data, whitens the strain to remove
    spectral lines (60Hz mains, 500Hz violin modes), and generates
    a Q-transform spectrogram to visualize the binary black hole merger.

Usage:
    python single_file_analysis.py --file data/L-L1_GW150914...hdf5
"""

import os
import glob
import h5py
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
            df=f['strain/Strain'].attrs['Xspacing']
            ts=TimeSeries(data,t0=t0,dt=df)
        merger_time = 1126259462.42
        print(f'looking for merger at GPS time {merger_time}')
       
        # Whitening the time series data and performing a Q-transform to visualize the chirp signal of the black hole merger
        # WHITENING:
        # We estimate the noise power spectral density (PSD) using Welch's method.
        # - fftlength=4: We use 4-second windows to calculate the PSD (0.25 Hz resolution).
        # - overlap=2: We overlap windows by 2 seconds (50%) to reduce variance.
        white=ts.whiten(4,2)
        zoom=white.crop(merger_time-1, merger_time+1)
        # frange= frequency range, qrange= quality factor range, outseg= output segment for the Q-transform
        q_trans=zoom.q_transform(frange=(30,400),qrange=(4,8),outseg=(merger_time-0.2,merger_time+0.2)) 
        
        # Plotting the Q-transform results to visualize the chirp signal of the black hole merger
        plot=q_trans.plot()
        ax=plot.gca()
        ax.set_title('Black Hole Chirp of GW150914')
        ax.set_yscale('log')
        ax.set_xlabel('Time (s)')
        ax.set_ylabel('Frequency (Hz)')
        
        # Saving the plot of the chirp signal to the output directory
        save_path=os.path.join(Out_Data,fname.replace('hdf5','_chirp.png'))
        plot.save(save_path)
        plot.close()
    except Exception as e:
        print(f'Error : {e} for file {fpath}')
print('completed')
