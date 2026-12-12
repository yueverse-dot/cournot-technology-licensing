
# Cournot Technology Licensing
# A computational model of technology licensing under Cournot competition.

def solve_cournot_model(a, c1, c2):
    """
    Solve the Cournot equilibrium before and after technology licensing.

    Assumptions:
    - Linear inverse demand: P = a - q1 - q2
    - Initial marginal costs: c1 < c2
    - Firm 1 licenses its technology to Firm 2.
    - Licensing fee F is a fixed transfer.
    - Both firms produce positive quantities before licensing.
    """

    if c1 >= c2:
        raise ValueError("The model requires c1 < c2.")

    if a + c1 <= 2 * c2:
        raise ValueError(
            "The pre-licensing interior equilibrium requires a + c1 > 2*c2."
        )

    # ---------------------------------
    # 1. Equilibrium before licensing
    # ---------------------------------

    q1_before = (a - 2*c1 + c2) / 3
    q2_before = (a - 2*c2 + c1) / 3

    Q_before = q1_before + q2_before
    P_before = a - Q_before

    # Consumer surplus
    CS_before = 0.5 * Q_before**2

    # Operating profits
    profit1_before = (P_before - c1) * q1_before
    profit2_before = (P_before - c2) * q2_before

    PS_before = profit1_before + profit2_before
    SW_before = CS_before + PS_before

    # ---------------------------------
    # 2. Equilibrium after licensing
    # ---------------------------------

    q1_after = (a - c1) / 3
    q2_after = (a - c1) / 3

    Q_after = q1_after + q2_after
    P_after = a - Q_after

    CS_after = 0.5 * Q_after**2

    # Operating profits, excluding the fixed fee
    profit1_after = (P_after - c1) * q1_after
    profit2_after = (P_after - c1) * q2_after

    PS_after = profit1_after + profit2_after
    SW_after = CS_after + PS_after

    # ---------------------------------
    # 3. Mutually beneficial fee interval
    # ---------------------------------

    F_min = profit1_before - profit1_after
    F_max = profit2_after - profit2_before

    # ---------------------------------
    # 4. Return results
    # ---------------------------------

    return {
        "Before Licensing": {
            "Firm 1 Output": q1_before,
            "Firm 2 Output": q2_before,
            "Total Output": Q_before,
            "Market Price": P_before,
            "Consumer Surplus": CS_before,
            "Producer Surplus": PS_before,
            "Social Welfare": SW_before
        },

        "After Licensing": {
            "Firm 1 Output": q1_after,
            "Firm 2 Output": q2_after,
            "Total Output": Q_after,
            "Market Price": P_after,
            "Consumer Surplus": CS_after,
            "Producer Surplus": PS_after,
            "Social Welfare": SW_after
        },

        "Changes": {
            "Delta CS": CS_after - CS_before,
            "Delta SW": SW_after - SW_before
        },

        "Licensing Fee": {
            "Minimum Fee": F_min,
            "Maximum Fee": F_max,
            "Mutually Beneficial": F_min <= F_max
        }
    }


# ---------------------------------
# 5. Run the model
# ---------------------------------

if __name__ == "__main__":

    # Set model parameters
    a = 100
    c1 = 20
    c2 = 30

    results = solve_cournot_model(a, c1, c2)

    print("COUR​​NOT TECHNOLOGY LICENSING")
    print("=" * 45)

    for scenario in ["Before Licensing", "After Licensing"]:

        print(f"\n{scenario}:")
        for indicator, value in results[scenario].items():
            print(f"{indicator}: {value:.2f}")

    print("\nChanges after licensing:")
    for indicator, value in results["Changes"].items():
        print(f"{indicator}: {value:.2f}")

    print("\nMutually beneficial licensing fee:")

    fee = results["Licensing Fee"]

    if fee["Mutually Beneficial"]:
        print(
            f"F must be between "
            f"{fee['Minimum Fee']:.2f} and "
            f"{fee['Maximum Fee']:.2f}"
        )
    else:
        print("No mutually beneficial fixed fee exists.")
