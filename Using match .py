try:
    status_code = int(input("Enter status code: "))
    print("your code means")
    match status_code:
        case 200:
            print("success")
        case 404:
            print("Bad request")
        case 401:
            print("Unauthorized")
        case 402:
            print("Payment required")
        case 403:
            print("Forbidden")
        case 404:
            print("Not found")
        case 500:
            print("Internal server error")

except:
    print("Please enter a valid status code")