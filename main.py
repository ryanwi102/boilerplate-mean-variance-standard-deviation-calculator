from mean_var_std import calculate
import pprint 

try:
    resultat_ok = calculate([0,1,2,3,4,5,6,7,8])
    print("Results of the test done sucessfully  :")
    pprint.pprint(resultat_ok)
except ValueError as e:
    print(f"Error : {e}")

try:
    calculate([1, 2, 3])
except ValueError as e:
    print(f"\nError test done : {e}")