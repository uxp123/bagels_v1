def format_percentage(value):
    if value == 'N/A':
        return 'N/A'
    return f"{value * 100:.1f}%"
   

def format_large_number(value):
    million = 10**6
    billion = 10**9
    trillion = 10**12

    if value == 'N/A':
        return 'N/A'
    elif value >= trillion:
        return f"${value / trillion:.1f}T"
    elif value >= billion:
        return f"${value / billion:.1f}B"
    elif value >= million:
        return f"${value / million:.1f}M"
    else:
        return f"${value:,.0f}"
    

if __name__ == "__main__":
    print(format_large_number(5215507972096))  # should print $5.2T
    print(format_large_number(12814000128))    # should print $12.8B
    print(format_large_number(500000000))      # should print $500.0M
    print(format_percentage(0.74144995))       # should print 74.1%
   



