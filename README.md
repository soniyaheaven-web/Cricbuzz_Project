# Cricbuzz Live Score Dashboard
This project fetches live cricket scores from Cricbuzz and displays them in a user-friendly them in a user-friendly dashboard using Streamlit.
We used the 'requests' library to connect to the Cricbuzz API.
The API endpoint used was '[mention the endpoint URL]'.
We created multiple pages in the Streamlit app. The main pages include a homepage, a live score page, a player stats page, SQL analysis page and curd operation page.
On the live score page, we display live scores, upcoming matches, and recent match details. 
We fetch this data directly from the API in real-time and show it in the Streamlit dashboard.
This is how we structured it: first, we fetch the live data, then we show it live on the app so users can see scores and match info in real-time.
On the player stats page, we display detailed biographical and performance information for each player. This includes their name, height, batting style, and their role (whether they are a batsman, bowler, etc.).
We also show their batting statistics like innings played, total runs, and average, as well as their bowling statistics like wickets then career information also shown in this page.
We use the API to fetch all this information for each player, so when a user types a player's name and searches, it shows all their details on the page.
On the SQL analysis page, I have solved a total of 25 questions. 
Each question can be selected from a list, and once you select a question and click "Run Query," the corresponding answer will be displayed below. Essentially, this page allows you to run SQL queries related to those 25 predefined questions and see the answers right there on the page.
In the CRUD operations section, we can manage player details. 
This includes reading existing player information, adding new player details, updating information for existing players, and finally deleting a player’s details if needed. Essentially, all four operations—Create, Read, Update, and Delete—can be performed here to fully manage the player records.
In summary, this project allows users to view live cricket scores, detailed player statistics, and run SQL-based analysis on match data. 
It also provides full CRUD functionality to manage player records.
With these features, the app offers a comprehensive tool for cricket enthusiasts and analysts.
