import numpy as np
from scipy.optimize import fsolve

def calculate_dls_target(overs_left, wickets_left, runs_forced, total_runs, total_overs):
    def dls_equation(target):
        expected_runs_per_over = (target - runs_forced) / overs_left
        expected_wickets_per_over = wickets_left / overs_left
        expected_points = expected_runs_per_over + expected_wickets_per_over * 10

        actual_points = runs_forced / (total_runs - runs_forced) * (total_overs - overs_left)
        return actual_points - expected_points

    target = fsolve(dls_equation, (total_runs + runs_forced) / 2)
    return int(np.ceil(target[0]))

def main():
    overs_left = float(input("Enter the remaining overs: "))
    wickets_left = int(input("Enter the remaining wickets: "))
    runs_forced = int(input("Enter the runs scored by the first team: "))
    total_runs = int(input("Enter the total runs scored in the match so far: "))
    total_overs = float(input("Enter the total overs in the match: "))

    target = calculate_dls_target(overs_left, wickets_left, runs_forced, total_runs, total_overs)
    print(f"The target score for the second team is: {target}")

if __name__ == "__main__":
    main()