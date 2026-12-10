ArchiSurance is a fictitious insurance company formed by merging three previously independent insurers: Home & Away, which sells homeowners' and travel insurance; PRO-FIT, which sells auto insurance; and Legally Yours, which sells legal expense insurance. Each former company is now a division with its own back office, and ArchiSurance sells directly to customers through print, web and direct marketing.

Create an ArchiMate Application Behavior view of the functions of the Home & Away policy administration application and the data objects it uses to create insurance policies.

The view shows a data object "Insurance Request Data", a data object "Insurance Policy Data", an application component "Home & Away Policy Administration", an application function "Policy Creation", an application function "Store Policy", an application function "Calculate Risk", an application function "Calculate Premium", an application function "Create Policy", a data object "Customer File Data" and an application service "Policy Creation Service".

"Home & Away Policy Administration" realizes "Policy Creation Service". "Store Policy" accesses "Customer File Data". "Calculate Risk" triggers "Calculate Premium". "Calculate Risk" accesses "Insurance Request Data". "Calculate Premium" triggers "Create Policy". "Create Policy" triggers "Store Policy". "Create Policy" accesses "Insurance Policy Data".
