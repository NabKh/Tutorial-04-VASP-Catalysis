#!/bin/bash
#===============================================================================
# SLURM Job Submission Script for VASP Calculations
# Tutorial 04: Practical DFT for Catalysis
# Author: Dr. Nabil Khossossi
#===============================================================================

#SBATCH --job-name=vasp_catalysis
#SBATCH --output=vasp_%j.out
#SBATCH --error=vasp_%j.err

# Resource allocation
#SBATCH --nodes=2
#SBATCH --ntasks-per-node=48
#SBATCH --cpus-per-task=1
#SBATCH --mem-per-cpu=4G

# Time limit (adjust based on your calculation)
#SBATCH --time=24:00:00

# Queue/partition (adjust for your cluster)
#SBATCH --partition=compute
#SBATCH --account=your_project_account

# Email notifications (optional)
#SBATCH --mail-type=BEGIN,END,FAIL
#SBATCH --mail-user=your.email@university.edu

#===============================================================================
# Environment Setup
#===============================================================================

echo "Job started at $(date)"
echo "Running on nodes: $SLURM_JOB_NODELIST"
echo "Total tasks: $SLURM_NTASKS"

# Load required modules (adjust for your cluster)
module purge
module load vasp/6.3.0
module load intel/2022
module load intelmpi/2022

# Set OpenMP threads
export OMP_NUM_THREADS=1

# VASP-specific environment variables
export VASP_PP_PATH=/path/to/potpaw_PBE

#===============================================================================
# Run VASP
#===============================================================================

# Navigate to calculation directory
cd $SLURM_SUBMIT_DIR

# Check input files exist
for file in INCAR POSCAR KPOINTS POTCAR; do
    if [ ! -f "$file" ]; then
        echo "ERROR: $file not found!"
        exit 1
    fi
done

echo "Input files verified."
echo "Starting VASP calculation..."

# Run VASP
srun vasp_std > vasp.out 2>&1

# Check if calculation completed successfully
if grep -q "reached required accuracy" OUTCAR; then
    echo "Calculation completed successfully!"
    STATUS="SUCCESS"
else
    echo "WARNING: Calculation may not have converged."
    STATUS="CHECK_CONVERGENCE"
fi

#===============================================================================
# Post-processing
#===============================================================================

echo "Running post-processing..."

# Extract key results
echo "=== Results Summary ===" > results_summary.txt
echo "Job ID: $SLURM_JOB_ID" >> results_summary.txt
echo "Date: $(date)" >> results_summary.txt
echo "" >> results_summary.txt

# Get total energy
ENERGY=$(grep "free  energy   TOTEN" OUTCAR | tail -1 | awk '{print $5}')
echo "Total Energy: $ENERGY eV" >> results_summary.txt

# Get number of ionic steps
NSTEPS=$(grep -c "LOOP+" OUTCAR)
echo "Ionic Steps: $NSTEPS" >> results_summary.txt

# Get maximum force
MAXFORCE=$(grep "FORCES:" OUTCAR | tail -1 | awk '{print $5}')
echo "Max Force: $MAXFORCE eV/A" >> results_summary.txt

# Check magnetic moment (if spin-polarized)
if grep -q "ISPIN  =      2" OUTCAR; then
    MAGMOM=$(grep "number of electron" OUTCAR | tail -1 | awk '{print $6}')
    echo "Total Magnetic Moment: $MAGMOM" >> results_summary.txt
fi

echo "" >> results_summary.txt
echo "Status: $STATUS" >> results_summary.txt

cat results_summary.txt

#===============================================================================
# Cleanup (optional)
#===============================================================================

# Remove large unnecessary files to save storage
# Uncomment if needed:
# rm -f WAVECAR CHG

echo "Job finished at $(date)"
