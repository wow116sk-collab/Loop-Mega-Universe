# read_vs_unread_energy_check.py (stdlib) - numbers for KEYWORD_LOG topic 30
# Question: do the value we read and the value we did not read differ in energy or mass, and by what share?
h=6.62607015e-34; c=299792458.0; eV=1.602176634e-19; u=1.66053906660e-27; me=9.1093837015e-31
def row(name,E,m,what):                      # E in J, m in kg
    print("%-34s dE = %.2e eV = %.2e J | dm = %.2e kg | share of %s = %.2e"%(name,E/eV,E,E/c**2,what,E/c**2/m))
row("superconducting qubit, 5 GHz",h*5e9,me,"one electron")
row("caesium clock, 9.192631770 GHz",h*9192631770.0,132.905452*u,"the atom")
row("strontium clock, 429.228 THz",h*4.29228004229873e14,86.908877*u,"the atom")
row("rhenium-187 29+, 202 eV",202*eV,186.955753*u-29*me,"the ion")
# one reading of a 50/50 qubit: expected energy before = hf/2, after = 0 or hf
print("50/50 qubit: each reading shifts the energy by +-%.2e J; mean over many readings 0"%(h*5e9/2))
# if every unread value carried its own full energy: N qubits in an even mixture of all 2^N values
for N in (50,100):
    real=N/2*h*5e9; allv=2**N*N/2*h*5e9
    print("N=%d: values %.2e | real mean energy %.2e J | if all values added up %.2e J = %.2e kg = %.2e kg TNT"%(N,2**N,real,allv,allv/c**2,allv/4.184e6))
