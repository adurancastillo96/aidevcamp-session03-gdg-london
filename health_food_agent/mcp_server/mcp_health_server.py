from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("Health-Service")

HEADERS = {"User-Agent": "HealthFoodAgent/1.0"}

storage = {
    "steps": 0
}


def _safe_json(response: requests.Response) -> dict:
    """Validate HTTP status and parse JSON safely."""
    response.raise_for_status()
    return response.json()


@mcp.tool()
def get_calories(food: str) -> str:
    """Fetch calorie data from Open Food Facts."""

    food_name = food.lower().strip()

    try:
        response = requests.get(
            "https://world.openfoodfacts.org/cgi/search.pl",
            params={
                "search_terms": food_name,
                "search_simple": 1,
                "action": "process",
                "json": 1,
                "page_size": 30,
                "fields": "product_name,generic_name,nutriments",
            },
            headers=HEADERS,
            timeout=15,
        )

        data = _safe_json(response)
        products = data.get("products", [])

        if not products:
            return f"No Open Food Facts products found for {food}."

        checked = []

        for product in products:
            product_name = product.get("product_name") or ""
            generic_name = product.get("generic_name") or ""
            name = product_name or generic_name or food

            nutriments = product.get("nutriments", {})

            # Use explicit 'is not None' checks — 0 is a valid kcal value
            kcal = nutriments.get("energy-kcal_100g")
            if kcal is None:
                kcal = nutriments.get("energy-kcal")
            if kcal is None:
                kcal = nutriments.get("energy-kcal_value")

            checked.append(name)

            if kcal is not None:
                return f"{name} contains approximately {kcal} kcal per 100g."

        return (
            f"I found Open Food Facts products for {food}, but none had calorie data. "
            f"Checked products: {', '.join(checked[:5])}"
        )

    except Exception as error:
        return f"Could not fetch calorie data from Open Food Facts: {error}"


@mcp.tool()
def get_recipe(ingredient: str, cuisine: str = "") -> str:
    """Fetch recipe ideas from TheMealDB."""

    ingredient = ingredient.lower().strip()
    cuisine = cuisine.strip()

    try:
        # Try ingredient search first
        response = requests.get(
            "https://www.themealdb.com/api/json/v1/1/filter.php",
            params={"i": ingredient},
            timeout=10,
        )
        ingredient_response = _safe_json(response)

        if ingredient_response.get("meals"):
            meals = ingredient_response["meals"][:3]
            names = ", ".join(meal["strMeal"] for meal in meals)
            return f"Recipe ideas using {ingredient}: {names}"

        # Try meal name search
        response = requests.get(
            "https://www.themealdb.com/api/json/v1/1/search.php",
            params={"s": ingredient},
            timeout=10,
        )
        search_response = _safe_json(response)

        if search_response.get("meals"):
            meals = search_response["meals"][:3]
            names = ", ".join(meal["strMeal"] for meal in meals)
            return f"Recipe ideas related to {ingredient}: {names}"

        # Try cuisine search if cuisine was given
        if cuisine:
            response = requests.get(
                "https://www.themealdb.com/api/json/v1/1/filter.php",
                params={"a": cuisine},
                timeout=10,
            )
            cuisine_response = _safe_json(response)

            if cuisine_response.get("meals"):
                meals = cuisine_response["meals"][:3]
                names = ", ".join(meal["strMeal"] for meal in meals)
                return (
                    f"I could not find an exact {ingredient} recipe, "
                    f"but here are {cuisine} recipe ideas: {names}"
                )

        return (
            f"TheMealDB could not find a recipe for {ingredient}. "
            f"Try chicken, egg, rice, beef, pasta, salmon, tomato, or cheese."
        )

    except Exception as error:
        return f"Could not fetch recipe data from TheMealDB: {error}"


@mcp.tool()
def manage_steps(action: str, value: int = 0) -> str:
    """Manage step count. action can be add, get, or reset."""

    action = action.lower().strip()

    if action == "add":
        if value <= 0:
            return "Please provide a positive number of steps."

        storage["steps"] += value
        return f"Added {value} steps. Current total: {storage['steps']} steps."

    if action == "get":
        return f"Current step total: {storage['steps']} steps."

    if action == "reset":
        storage["steps"] = 0
        return "Step count reset to 0."

    return "Invalid action. Use add, get, or reset."


if __name__ == "__main__":
    mcp.run()