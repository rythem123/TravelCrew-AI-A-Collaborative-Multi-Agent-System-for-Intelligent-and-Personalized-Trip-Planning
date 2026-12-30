
from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
# from backend import run_travel_agent


if __name__ == "__main__":

    user_input = input("Enter your travel query: ")

    # response = run_travel_agent(
    #     user_input=user_input,
    #     thread_id="test_user"
    # )

    # res=tavily_search("Best hotels in haridwar near railway statghjhjhion") 
    res=search_flights("Plan a 7 days trip from India to Nepal") 


    print(res)
    # print(response["answer"])
