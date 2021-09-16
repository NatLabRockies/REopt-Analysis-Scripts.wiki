# Root URL
The root URL for accessing the API is **ht<span>tps://</span>developer.nrel.gov/api/reopt**. 
#### All other URL's build on top of this one, which we will designate as **host**.

# API Versions
The next directory of any URL is determined by which version of the API you wish to access. The safest and recommended directory is the **stable/** directory. The **stable/** directory currently points to **v1/**. The second version of the API is under development and will be accessible via **v2/** or **dev/** very soon. 
#### We will use **stable/** in all of the following examples.

# Analysis Endpoints
The analysis endpoints facilitate posting a REopt™ analysis job, retrieving the results, downloading a proforma, and obtaining some statistics related to how long a given energy system can meet a site critical load during electrical outages.

## host/stable/job
#### HTTP method: POST
This URL is where you POST your Scenario to by optimized by REopt. If the inputs are valid, then the API will return a `run_uuid` that can be used to access results, the proforma, and resilience statistics. [Go here](https://github.com/NREL/REopt-API-Analysis/wiki/Job-Inputs) for information on all the inputs for a job.

## host/stable/job/`run_uuid`/results
#### HTTP method: GET
After POST'ing a valid job you will receive a `run_uuid`. To check for your results you use a GET method at this URL. [Go here](https://github.com/NREL/REopt-API-Analysis/wiki/Job-Outputs) for information on all the outputs for a job.

## host/stable/job/`run_uuid`/proforma
#### HTTP method: GET
Returns a spreadsheet proforma in Excel format. Access this endpoint in a browser to automatically download the file.

## host/outagesimjob
#### HTTP method: POST
After POST'ing a valid job you will receive a `run_uuid`. Once your status is "optimal" (returned from the job/`run_uuid`/results endpoint). You can POST an outagesimjob that will run the outage simulator using your results to calculate outage survivability metrics of the cost-optimal energy system. This endpoint starts a two step process similar to the job endpoint (see next endpoint). Your post will look like:
```
{"run_uuid": "288523d9-b3ca-491b-a490-27b10c384ce1"}
```

## host/stable/outagesimjob/`run_uuid`/results
#### HTTP method: GET
Returns descriptive statistics of resilience metrics explaining how long the system can function during outages.

# Reference Data Endpoints
These endpoints are provide information on input defaults as well as filters that are used for input validation (primarily related to the job/ endpoint).

## host/stable/help
#### HTTP method: GET
Provides a JSON response detailing the input parameters, including data formats, minimum and maximum allowable values, and dependencies with related parameters.

## host/stable/invalid_urdb
#### HTTP method: GET
Provides a list of known invalid Utility Rate Database labels, i.e. rates they may have incomplete information or cannot be modeled.

## host/stable/annual_kwh
#### HTTP method: GET
Provides the annual kWh consumed by a Department of Energy Commercial Reference Building. These values are useful if you need a starting point for an unknown site load.
Query parameters include:
- doe_reference_name
- latitude
- longitude

## host/stable/simulated_load
#### HTTP method: GET
Provides the annual energy timeseries for a `LoadProfile`, `LoadProfileBoilerFuel`, or `LoadProfileChillerThermal` based on the Department of Energy Commercial Reference Building (CRB) dataset. Only one load profile type can be returned based on the load_type specified. By default, load_type is assumed to be 'electric'.

#### Electric
When `load_type` is 'electric' a LoadProfile is constructed. Query parameters include:
- load_type
- doe_reference_name
- latitude
- longitude
- annual_kwh
- monthly_totals_kwh (alternative to annual_kwh)

**Note:** monthly_totals_kwh can be a list of 12 values (e.g. [100,200,350,400,600,900,1000,1200,600,500,400,300]) or broken out into 12 0-indexed parameters (i.e. monthly_totals_kwh[0]=100,monthly_totals_kwh[0]=200,monthly_totals_kwh[0]=350,...). Also, if neither annual_kwh or monthly_totals_kwh are provided, a default annual energy consumption will be assumed based on the CRB dataset.

When load_type is 'electric' response attributes include: loads_kw, annual_kwh, min_kw, mean_kw, max_kw

#### Heating
When load_type is 'heating', a LoadProfileBoilerFuel is constructed. Query parameters include:
- load_type
- doe_reference_name
- latitude
- longitude
- annual_mmbtu
- monthly_mmbtu (alternative to annual_mmbtu)
**Note:** monthly_mmbtu can be a list of 12 values (e.g. [100,200,350,400,600,900,1000,1200,600,500,400,300]) or broken out into 12 0-indexed parameters (i.e. monthly_mmbtu[0]=100,monthly_mmbtu[0]=200,monthly_mmbtu[0]=350,...). Also, if neither annual_mmbtu or monthly_mmbtu are provided, a default annual energy consumption will be assumed based on the CRB dataset.

When load_type is 'heating' response attributes include: loads_mmbtu, annual_mmbtu, min_mmbtu, mean_mmbtu, max_mmbtu

#### Cooling
When load_type is 'cooling', a LoadProfileChillerThermal is constructed. Query parameters include:
- load_type
- doe_reference_name
- latitude
- longitude
- annual_tonhour
- monthly_tonhour (alternative to annual_tonhour)
- chiller_cop
- max_thermal_factor_on_peak_load
**Note:** monthly_tonhour can be a list of 12 values (e.g. [100,200,350,400,600,900,1000,1200,600,500,400,300]) or broken out into 12 0-indexed parameters (i.e. monthly_tonhour[0]=100,monthly_tonhour[0]=200,monthly_tonhour[0]=350,...). Also, if neither annual_tonhour or monthly_tonhour are provided, a default annual energy consumption will be assumed based on the CRB dataset. Furthermore, if max_thermal_factor_on_peak_load is not provided, the default as specified in  will be used. A default chiller_cop will also be calculated based on the load if one is not provided.

When load_type is 'heating' and the input parameters as described have been provided, response attributes include: loads_ton, annual_tonhour, min_ton, mean_ton, max_ton, chiller_cop