import datetime

def get_current_year():
    return datetime.datetime.now().year

def display_current_year():
    year = get_current_year()
    print(f"Current Year: {year}")
    return year

if __name__ == "__main__":
    display_current_year()