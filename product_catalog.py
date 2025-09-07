








from product_data import products

# TODO: Step 1 - Print out the products to see the data that you are working with.
print(products)


# TODO: Step 2 - Create a list called customer_preferences and store the user preference in this list.
customer_preferences = []

response = ""
while response != "N":
    preference = input("Input a preference: ")
    # Add the customer preference to the list
    customer_preferences.append(preference)   # ✅ inside loop
    response = input("Do you want to add another preference? (Y/N): ").upper()


# TODO: Step 3 - Convert customer_preferences list to set to eliminate duplicates.
customer_preferences_set = set(customer_preferences)


# TODO: Step 4 - Convert the product tags to sets in order to allow for faster comparisons.
converted_products = []
for product in products:
    converted_products.append({
        "name": product["name"],
        "tags": set(product["tags"])
    })


# TODO: Step 5 - Write a function to calculate the number of matching tags
def count_matches(product_tags, customer_tags):
    '''
    Args:
        product_tags (set): A set of tags associated with a product.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        int: The number of matching tags between the product and customer.
    '''
    return len(product_tags.intersection(customer_tags))


# TODO: Step 6 - Write a function that loops over all products and returns a sorted list of matches
#Here I  have to loop through each product in the list I will count how many tags match the customer's preferences as well with the count matches function from earlier.

def recommend_products(products, customer_tags):
    '''
    Args:
        products (list): A list of product dictionaries.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        list: A list of products containing product names and their match counts.
    '''
    recommendations = []
    for product in products:
        matches = count_matches(product["tags"], customer_tags)
        recommendations.append((product["name"], matches))  # store as (name, score)

    # Sort products so that highest matches appear first
    recommendations.sort(key=lambda x: x[1], reverse=True)
    return recommendations


# TODO: Step 7 - Call your function and print the results
results = recommend_products(converted_products, customer_preferences_set)

print("\nRecommended Products:")
for name, score in results:
    print(f"- {name} ({score} match(es))")


# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why? Answered Below
# 2. How might this code change if you had 1000+ products? Answered Below




#To begin with some of the things from the original template, the first thing I needed to do is import the data becauase obviously you cant do anything with the data unless you make sure python knows that its there. Each product has a name and a tag which displays the name of the item to the customer and also the tags which are inputed by the user into the search preferences. The second step involved including code that would take the customers input and put it into a memory slot being the customer_preferences list. Everytime there was another input it would be added to the list, this sets my code up later in the program to filter through the preferences and find what they match up with. In step 2 I included a while loop because I believed it was the most effective and sensible option since you are asking a Y/N prompt after every input. Once N is typed the loop stops and the program moves onto the next part. The append part obviously writes each input on to the list and saved for later. The third step involved finding a way to remove duplicates with a set, we know from the fundamentals in python, a set and a list are different because of the ability to have duplicates. This means in a list you can have to "cheeseburgers", but in a set you can only have one. You could potentially use a set from the start, but the good thing about using a list and converting it to a set at a later time is, you can see that the person input duplicate preferences instead of just registering one. Also I believe thats what you wanted us to do. In the fourth set, I used a new list called converted_products and a for loop to convert the product tags into a set. The reason we use a set here is a good one. Lets say that there were 1000 products which each had 20 tags in a list of customer tags, python would check every single one of those elements slowing down the program and potentially crashing the program or causing high resource demands for it to run. However, with the power of intersections and sets wyhich is cleaner and python no longer checks every single element the intersections find things in common among the sets and remove duplicates. In step 5 I had to implement a count matches function, what this does is uses the intersection function in order to find items the correspond between sets and count them this gives us a number which determines a score. This function was written for convenience and reusability, not necesarily something niche and exclusive. In step 6 i defined a recommend products function to calculate which products had the most shared tags and were ranked that way. So then the results are printed out and a for loop is used which gives us the name and the score I spoke about earlier which is how many matches there are. You could push this code further by adding a database of descriptions and prices for the products as well, and eventually implement it to a website and add purchase and shipping methods and such. The possibilities are endless with this program. This is smilar to the python guessing game I made a while back with a friend. Also if this was a 1000+ product catalog then I may have to implement dictionaries and external databases in order to speed up lookups. But the set style that is used here still may be able to work with all of those being added. Sorting also helps to order the products and Im sure I'd keep most of this code.