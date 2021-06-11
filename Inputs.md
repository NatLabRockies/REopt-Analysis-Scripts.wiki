# API Inputs 
The inputs schema defines how a job submitted to the job endpoint can be submitted. Inputs are replicated in results responses to make rerunning and validating jobs easier.

 - [Scenario](#Scenario)
 - [Optimization](#Optimization)
 - [Site](#Site)
 - [Financial](#Financial)
 - [LoadProfile](#LoadProfile)
 - [ElectricTariff](#ElectricTariff)
 ### <a name=Scenario></a>Scenario 

|                  | Description                                                  | Type    | Default              |
| :--------------- | :----------------------------------------------------------- | :------ | :------------------- |
| **api_version**  |                                                              | Integer | 2                    |
| **user_uuid**    | The assigned unique ID of a signed in REopt user.            | String  |                      |
| **webtool_uuid** | The unique ID of a scenario created by the REopt Lite Webtool. Note that this ID can be shared by several REopt Lite API Scenarios (for example when users select a 'Resilience' analysis more than one REopt API Scenario is created). | String  |                      |
| **job_type**     |                                                              | String  | 'developer.nrel.gov' |
| **description**  |                                                              | String  |                      |
| **status**       |                                                              | String  |                      |
| **created**      |                                                              |         |                      |

### <a name=Optimization></a>Optimization 

|                          | Description                                                  | Type          | Default | Min   | Max   |
| :----------------------- | :----------------------------------------------------------- | :------------ | :------ | :---- | :---- |
| **timeout_seconds**      | The number of seconds allowed before the optimization times out. | Integer       | 420     | 1.0   | 420.0 |
| **time_steps_per_hour**  |                                                              | Integer       | 1       |       |       |
| **optimality_tolerance** | The threshold for the difference between the solution's objective value and the best possible value at which the solver terminates | List of Float | 0.001   | 1e-05 | 10.0  |

### <a name=Site></a>Site 

|                                      | Description                                                  | Type          | Default | Min    | Max          |
| :----------------------------------- | :----------------------------------------------------------- | :------------ | :------ | :----- | :----------- |
| **latitude**                         | The approximate latitude of the site in decimal degrees.     | List of Float |         | -90.0  | 90.0         |
| **longitude**                        | The approximate longitude of the site in decimal degrees.    | List of Float |         | -180.0 | 180.0        |
| **address**                          | A user defined address as optional metadata (street address, city, state or zip code) | String        |         |        |              |
| **land_acres**                       | Land area in acres available for PV panel siting.            | List of Float |         | 0.0    | 1000000.0    |
| **roof_squarefeet**                  | Area of roof in square feet available for PV siting          | List of Float |         | 0.0    | 1000000000.0 |
| **year_one_emissions_bau_lb_C02**    |                                                              | List of Float |         |        |              |
| **outdoor_air_temp_degF**            |                                                              | List of Float | list    |        |              |
| **elevation_ft**                     | Site elevation (above sea sevel), units of feet.             | List of Float | 0.0     | 0.0    | 15000.0      |
| **renewable_electricity_energy_pct** |                                                              | List of Float |         |        |              |

### <a name=Financial></a>Financial 

|                                           | Description                                                  | Type          | Default | Min  | Max       |
| :---------------------------------------- | :----------------------------------------------------------- | :------------ | :------ | :--- | :-------- |
| **analysis_years**                        | Analysis period in years. Must be integer.                   | Integer       | 25      | 1.0  | 75.0      |
| **escalation_pct**                        | Annual nominal utility electricity cost escalation rate.     | List of Float | 0.023   | -1.0 | 1.0       |
| **om_cost_escalation_pct**                | Annual nominal O&M cost escalation rate                      | List of Float | 0.025   | -1.0 | 1.0       |
| **offtaker_discount_pct**                 | Nominal energy offtaker discount rate. In single ownership model the offtaker is also the generation owner. | List of Float | 0.083   | 0.0  | 1.0       |
| **offtaker_tax_pct**                      | Host tax rate                                                | List of Float | 0.26    | 0.0  | 0.999     |
| **value_of_lost_load_us_dollars_per_kwh** | Value placed on unmet site load during grid outages. Units are US dollars per unmet kilowatt-hour. The value of lost load (VoLL) is used to determine the avoided outage costs by multiplying VoLL [$/kWh] with the average number of hours that the critical load can be met by the energy system (determined by simulating outages occuring at every hour of the year), and multiplying by the mean critical load. | List of Float | 100     | 0.0  | 1000000.0 |
| **microgrid_upgrade_cost_pct**            | Additional cost, in percent of non-islandable capital costs, to make a distributed energy system islandable from the grid and able to serve critical loads. Includes all upgrade costs such as additional laber and critical load panels. | List of Float | 0.3     | 0.0  | 1.0       |
| **third_party_ownership**                 | Specify if ownership model is direct ownership or two party. In two party model the offtaker does not purcharse the generation technologies, but pays the generation owner for energy from the generator(s). |               | False   |      |           |
| **owner_discount_pct**                    | Nominal generation owner discount rate. Used for two party financing model. In two party ownership model the offtaker does not own the generator(s). | List of Float | 0.083   | 0.0  | 1.0       |
| **owner_tax_pct**                         | Generation owner tax rate. Used for two party financing model. In two party ownership model the offtaker does not own the generator(s). | List of Float | 0.26    | 0.0  | 0.999     |

### <a name=LoadProfile></a>LoadProfile 

|                                                              | Description                                                  | Type          | Default | Min  | Max         | Dependency             |
| :----------------------------------------------------------- | :----------------------------------------------------------- | :------------ | :------ | :--- | :---------- | :--------------------- |
| **possible_sets**                                            | ["loads_kw"], ["doe_reference_name", "monthly_totals_kwh"], ["annual_kwh", "doe_reference_name"], ["doe_reference_name"] |               |         |      |             |                        |
| **DOE_REFERENCE_NAME**                                       |                                                              | String        |         |      |             |                        |
| **doe_reference_name** <br> *Required, replacement(s) available* | Simulated load profile from DOE <a href='https: //energy.gov/eere/buildings/commercial-reference-buildings' target='blank'>Commercial Reference Buildings</a> | String        | list    |      |             | ['monthly_totals_kwh'] |
| **annual_kwh** <br> *Required, replacement(s) available*     |                                                              | List of Float |         |      |             | ['doe_reference_name'] |
| **percent_share**                                            | Percentage share of the types of building for creating hybrid simulated building and campus profiles. | List of Float | 100     | 1.0  | 100.0       |                        |
| **year**                                                     | Year of Custom Load Profile. If a custom load profile is uploaded via the loads_kw parameter, it is important that this year correlates with the load profile so that weekdays/weekends are determined correctly for the utility rate tariff. If a DOE Reference Building profile (aka 'simulated' profile) is used, the year is set to 2017 since the DOE profiles start on a Sunday. | Integer       | 2020    | 1.0  | 9999.0      |                        |
| **monthly_totals_kwh** <br> *Required, replacement(s) available* | Monthly site energy consumption from electricity series (an array 12 entries long), in kWh, used to scale simulated default building load profile for the site's climate zone | List of Float | 1.0e8   | 0.0  | 100000000.0 | ['doe_reference_name'] |
| **loads_kw** <br> *Required, replacement(s) available*       |                                                              | List of Float | list    |      |             |                        |
| **critical_loads_kw**                                        |                                                              | List of Float | list    |      |             |                        |
| **loads_kw_is_net**                                          | If there is existing PV, must specify whether provided load is the net load after existing PV or not. |               | True    |      |             |                        |
| **critical_loads_kw_is_net**                                 | If there is existing PV, must specify whether provided load is the net load after existing PV or not. |               | False   |      |             |                        |
| **outage_start_time_step**                                   | Time step that grid outage starts. Must be less than outage_end. | Integer       |         | 1.0  | 35040.0     |                        |
| **outage_end_time_step**                                     | Time step that grid outage ends. Must be greater than outage_start. | Integer       |         | 1.0  | 35040.0     |                        |
| **critical_load_pct**                                        | Critical load factor is multiplied by the typical load to determine the critical load that must be | List of Float | 0.5     | 0.0  | 2.0         |                        |
| **outage_is_major_event**                                    | Boolean value for if outage is a major event, which affects the avoided_outage_costs_us_dollars. If |               | True    |      |             |                        |

### <a name=ElectricTariff></a>ElectricTariff 

|                                                              | Description                                                  | Type          | Default | Min  | Max          | Dependency                                           |
| :----------------------------------------------------------- | :----------------------------------------------------------- | :------------ | :------ | :--- | :----------- | :--------------------------------------------------- |
| **possible_sets**                                            | ["urdb_response"], ["blended_monthly_demand_charges_us_dollars_per_kw", "blended_monthly_rates_us_dollars_per_kwh"], ["blended_annual_demand_charges_us_dollars_per_kw", "blended_annual_rates_us_dollars_per_kwh"], ["urdb_label"], ["urdb_utility_name", "urdb_rate_name"], ["tou_energy_rates_us_dollars_per_kwh"] |               |         |      |              |                                                      |
| **urdb_utility_name** <br> *Required, replacement(s) available* | Name of Utility from <a href='https: //openei.org/wiki/Utility_Rate_Database' target='blank'> Utility Rate Database</a> | String        |         |      |              | ['urdb_rate_name']                                   |
| **urdb_rate_name** <br> *Required, replacement(s) available* | Name of utility rate from <a href='https: //openei.org/wiki/Utility_Rate_Database' target='blank'> Utility Rate Database</a> | String        |         |      |              | ['urdb_utility_name']                                |
| **urdb_label** <br> *Required, replacement(s) available*     | Label attribute of utility rate structure from <a href='https: //openei.org/services/doc/rest/util_ rates/?version=3' target='blank'>Utility Rate Database API</a> | String        |         |      |              |                                                      |
| **blended_monthly_rates_us_dollars_per_kwh** <br> *Required, replacement(s) available* | Array (length of 12) of blended energy rates (total monthly energy in kWh divided by monthly cost in $) | List of Float | list    |      |              | ['blended_monthly_demand_charges_us_dollars_per_kw'] |
| **blended_monthly_demand_charges_us_dollars_per_kw** <br> *Required, replacement(s) available* | Array (length of 12) of blended demand charges (demand charge cost in $ divided by monthly peak demand in kW) | List of Float | list    |      |              | ['blended_monthly_rates_us_dollars_per_kwh']         |
| **blended_annual_rates_us_dollars_per_kwh** <br> *Required, replacement(s) available* | Annual blended energy rate (total annual energy in kWh divided by annual cost in $) | List of Float | 0       |      |              | ['blended_annual_demand_charges_us_dollars_per_kw']  |
| **blended_annual_demand_charges_us_dollars_per_kw** <br> *Required, replacement(s) available* | Annual blended demand rates (annual demand charge cost in $ divided by annual peak demand in kW) | List of Float | 0       |      |              | ['blended_annual_rates_us_dollars_per_kwh']          |
| **net_metering_limit_kw**                                    | Upper limit on the total capacity of technologies that can participate in net metering agreement. | List of Float | 0       | 0.0  | 1000000000.0 |                                                      |
| **interconnection_limit_kw**                                 | Limit on system capacity size that can be interconnected to the grid | List of Float | 1.0e8   | 0.0  | 1000000000.0 |                                                      |
| **wholesale_rate_us_dollars_per_kwh**                        | Price of electricity sold back to the grid in absence of net metering or above net metering limit. The total annual kWh that can be compensated under this rate is restricted to the total annual site-load in kWh. Can be a scalar value, which applies for all-time, or an array with time-sensitive values. If an array is input then it must have a length of 8760, 17520, or 35040. The inputed array values are up/down-sampled using mean values to match the Scenario time_steps_per_hour. | List of Float | 0       | 0.0  |              |                                                      |
| **wholesale_rate_above_site_load_us_dollars_per_kwh**        | Price of electricity sold back to the grid above the site load, regardless of net metering. Can be a scalar value, which applies for all-time, or an array with time-sensitive values. If an array is input then it must have a length of 8760, 17520, or 35040. The inputed array values are up/down- sampled using mean values to match the Scenario time_steps_per_hour. | List of Float | list    | 0.0  |              |                                                      |
| **urdb_response** <br> *Required, replacement(s) available*  | Utility rate structure from <a href='https: //openei.org/services/doc/rest/util_rates/?version=3' target='blank'>Utility Rate Database API</a> |               |         |      |              |                                                      |
| **add_blended_rates_to_urdb_rate**                           | Set to 'true' to add the monthly blended energy rates and demand charges to the URDB rate schedule. Otherwise, blended rates will only be considered if a URDB rate is not provided. |               | False   |      |              |                                                      |
| **add_tou_energy_rates_to_urdb_rate**                        | Set to 'true' to add the tou energy rates to the URDB rate schedule. Otherwise, tou energy rates will only be considered if a URDB rate is not provided. |               | False   |      |              |                                                      |
| **tou_energy_rates_us_dollars_per_kwh** <br> *Required, replacement(s) available* | Time-of-use energy rates, provided by user. Must be an array with length equal to number of timesteps per year. Hourly or 15 minute rates allowed. | List of Float | list    |      |              |                                                      |
| **emissions_factor_series_lb_CO2_per_kwh**                   | Carbon Dioxide emissions factor over all hours in one year. Can be provided as either a single constant fraction that will be applied across all timesteps, or an annual timeseries array at an hourly (8,760 samples), 30 minute (17,520 samples), or 15 minute (35,040 samples) resolution. | List of Float | list    |      |              |                                                      |
| **chp_standby_rate_us_dollars_per_kw_per_month**             | Standby rate charged to CHP based on CHP electric power size | List of Float | 0       | 0.0  | 1000.0       |                                                      |
| **chp_does_not_reduce_demand_charges**                       | Boolean indicator if CHP does not reduce demand charges      |               | False   |      |              |                                                      |
| **emissions_region**                                         |                                                              | String        |         |      |              |                                                      |
| **coincident_peak_load_active_timesteps**                    | The optional coincident_peak_load_charge_us_dollars_per_kw will apply at the max grid-purchased power during these timesteps. Note timesteps are indexed to a base of 1 not 0. | List of Float | list    |      |              |                                                      |
| **coincident_peak_load_charge_us_dollars_per_kw**            | Optional coincident peak demand charge that is applied to the max load during the timesteps specified in coincident_peak_load_active_timesteps | List of Float | list    | 0.0  | 100000000.0  |                                                      |
| **loads_ton**                                                | Typical electric chiller load for all hours in one year.     | List of Float | list    |      |              |                                                      |
| **annual_tonhour**                                           | Annual electric chiller energy consumption, in ton-hours, used to scale simulated default electric chiller load profile for the site's climate zone | List of Float |         | 0.0  | 100000000.0  |                                                      |
| **monthly_tonhour**                                          | Monthly electric chiller energy consumption series (an array 12 entries long), in ton-hours, used to scale simulated default electric chiller load profile for the site's climate zone | List of Float | list    | 0.0  | 100000000.0  |                                                      |
| **annual_fraction**                                          | Annual electric chiller energy consumption scalar (i.e. fraction of total electric load, used to scale simulated default electric chiller load profile for the site's climate zone | List of Float |         | 0.0  | 1.0          |                                                      |
| **monthly_fraction**                                         | Monthly electric chiller energy consumption scalar series (i.e. 12 fractions of total electric load by month), used to scale simulated default electric chiller load profile for the site's climate zone. | List of Float | list    | 0.0  | 1.0          |                                                      |
| **loads_fraction**                                           | Typical electric chiller load proporion of electric load series (unit is a percent) for all time steps in one year. | List of Float | list    | 0.0  | 100000000.0  |                                                      |
| **doe_reference_name**                                       |                                                              | String        | list    |      |              |                                                      |
| **percent_share**                                            | Percentage share of the types of building for creating hybrid simulated building and campus profiles. | List of Float | list    | 0.0  | 100.0        |                                                      |
| **chiller_cop**                                              | Existing electric chiller system coefficient of performance - conversion of electricity to usable cooling thermal energy | List of Float |         | 0.0  | 20.0         |                                                      |