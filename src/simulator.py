SCENARIOS={
 "api_latency":{"impact":"Customer API slow after release","first_checks":["error rate","latency by version","database saturation"],"rollback_if":"p95 latency doubles for 15 minutes"},
 "data_mismatch":{"impact":"Imported records missing fields","first_checks":["source count","mapping rules","rejected rows"],"rollback_if":"customer-visible data is incorrect"},
 "auth_failure":{"impact":"Pilot users cannot sign in","first_checks":["identity provider status","redirect URI","group mapping"],"rollback_if":"executive pilot blocked over 30 minutes"},
}
def incident(name):
    s=SCENARIOS[name]
    return {**s,"customer_update":f"We are investigating: {s['impact']}. Next update in 30 minutes."}
if __name__=="__main__": print(incident("api_latency"))
