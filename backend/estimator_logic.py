def get_surface_coverage():


    while True:
        try:
            sq_ft = float(input("Specify the surface in square feet: "))
            if sq_ft <= 0:
                print("Please enter a positive number")
                continue
            return sq_ft
        except ValueError:
            print("Please enter a valid number.")


def get_rate(project_type, price_list):


    return price_list.get(project_type)


def calculate_total_price(rate, project_type, sq_ft):
    if project_type in ["electrical", "plumbing"]:
        return rate
    else:
        return sq_ft * rate


def get_project_type(price_list):
    while True:
        project_type = input(
            "Specify project type (flooring/painting/electrical/tiling/drywall/plumbing): "
        ).lower()

        if project_type in price_list:
            return project_type

        print("Invalid project type. Please try again.")
