# WebScraping-and-DataAcqusition-for-GP4
Potential Data Sources
1.	TomTom Move: https://move.tomtom.com/ This gives insights into traffic distribution within an area for a specific time and day. It is primarily useful for observing relative traffic intensities. We can utilize this data source to identify congestion patterns and selecting potential routes and pickup locations. This is relevant for our RQ because it can help us identify when and where ridesharing could fit into existing traffic flows. Concerning ethics, traffic data may be derived from location traces. Therefore, we should only work with aggregated numbers and verify licensing and privacy conditions. 
2.	Basec: https://www.basec.nl This allows vehicle counts per time interval which reveals traffic intensity. Scraping relevant locations in Amsterdam Noord could provide us with time dependent data for demand pattern analysis. Therefore its relevant for our RQ, because it could give us insights on peak demand periods and locations for potential vehicle deployment. We can work with this data in an ethical manner by respecting the website terms and only collecting relevant public data.
3.	Parkeerdruk: https://maps.amsterdam.nl/parkeerdruk/ This is a public municipal parking data source which can be used to identify areas with high parking occupancy. This can indicate where shared mobility might reduce demand for private parking. It is relevant for our RQ, because parking demand is part of our project’s objective of reducing stationary private cars.
4.	Public API for parking spaces	Rest API	ReadTheDocs
5.	Vehicle fleet	Rest API	ReadTheDocs	Limited accessibility – request from Urgenda
6.	Road network Municipality of Amsterdam  Rest API      ReadTheDocs
7.	Geospatial data of Amsterdam’s non-residential locations, could be helpful to model possible destinations of residents https://maps.amsterdam.nl/functiekaart/  
8.	Electric charging points: https://www.amsterdam.nl/en/parking/electric-charging/ 
9.	Traffic forecast: https://maps.amsterdam.nl/verkeersprognoses/ This map forecasts the heaviness of traffic. This can be used to visualize whether we can reduce the traffic in target area, compared to the forecasted or ride-hailing would actually increase urban traffic and congestion.
10.	“Unpack Noord”:  https://maps.amsterdam.nl/aanpak_noord/ The map with local communities and neighbourhood cooperations in Amsterdam Noord. Already existing links between neighbours can improve the adoption of cooperative mobility service. Many interventions already focus on traffic issues in neighbourhoods, also, targeting occuring bottlenecks in the area.
11.	Huge dataset on neighbourhoods in amsterdam, has to be filtered by relevant areas https://opendata.cbs.nl/#/CBS/nl/dataset/86165NED/table 
(Note: In municipal boundaries updated since March 2022, the 15 wijken above use codes NA through NQ—note that NI and NO are skipped in the municipal alphabetization to avoid confusion with numbers 1 and 0. If you are looking at pre-2022 historical CBS tables, Noord was divided into 14 wijken numbered Wijk 60 through Wijk 73.)
12.	Multiple maps/datasets on traffic https://maps-vervoerregio.nl/ 
13.	This map allows separating municipality of Amsterdam Noord and showcases traffic disruptions, which will help to manage routing of the fleet https://melvin.ndw.nu/public?areas=1136&areaBuffer=TRUE&predefinedPeriod=FROM_TODAY 
14. CBS Dataset that contains the amount of people with a drivers license, categorised by age and region: https://www.cbs.nl/nl-nl/cijfers/detail/83488NED
15. Mobility per person: https://www.cbs.nl/nl-nl/cijfers/detail/84713NED
16. Active vehicles in The Netherlands: https://opendata.cbs.nl/#/CBS/nl/dataset/85237NED/table?ts=1793364122468
