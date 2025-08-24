import math
def main():
    angle_deg = float(input("Enter an angle in degrees: "))
    angle_rad = math.radians(angle_deg)
    sin_val = math.sin(angle_rad)
    cos_val = math.cos(angle_rad)
    print(f"\nsin({angle_deg}°) = {round(sin_val, 3)}")
    print(f"cos({angle_deg}°) = {round(cos_val, 3)}")
    if math.isclose(cos_val, 0, abs_tol=1e-9):
        print(f"tan({angle_deg}°) = undefined (cosine is zero)")
    else:
        tan_val = math.tan(angle_rad)
        print(f"tan({angle_deg}°) = {round(tan_val, 3)}")
if __name__ == "__main__":
    main()
