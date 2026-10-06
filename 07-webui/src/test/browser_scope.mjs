// Functional browser cases must not start the later resource measurement phase.
const {chromium}=await import(process.env.PLAYWRIGHT_MODULE??'playwright');
const launch=chromium.launchPersistentContext.bind(chromium);
let blocked=0;
chromium.launchPersistentContext=async(...args)=>{
 const context=await launch(...args);
 await context.route('**/api/resources',route=>{blocked++;return route.abort('blockedbyclient');});
 return context;
};
process.on('exit',()=>console.log('RESOURCE_SAMPLING_SUPPRESSED',blocked));
