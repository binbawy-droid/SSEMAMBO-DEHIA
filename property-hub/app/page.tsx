"use client";

import { useEffect, useMemo, useState } from "react";
import { createClient, SupabaseClient } from "@supabase/supabase-js";
import { Search, MapPin, BedDouble, Bath, Maximize2, ArrowRight, Plus, Menu, X, UserRound, ShieldCheck, Building2, Globe2, Heart, SlidersHorizontal, Mail, Phone, CheckCircle2, LogOut, LayoutDashboard, Home, KeyRound } from "lucide-react";

type Listing = {
  id: string; title: string; description: string; listing_type: "rent"|"sale"|"lease";
  property_type: string; country: string; city: string; address?: string; currency: string; price: number;
  price_period?: string; bedrooms?: number; bathrooms?: number; area_value?: number; area_unit?: string;
  images?: string[]; featured?: boolean; created_at?: string; owner_id?: string; status?: string;
};
const demo: Listing[] = [
  { id:"demo-1", title:"Contemporary family residence", description:"Bright, spacious living with a private garden and secure parking.", listing_type:"rent", property_type:"house", country:"Uganda", city:"Kampala", currency:"UGX", price:2800000, price_period:"month", bedrooms:4, bathrooms:3, area_value:240, area_unit:"sqm", images:[], featured:true },
  { id:"demo-2", title:"Modern city apartment", description:"A well-planned apartment close to business, dining and transport.", listing_type:"sale", property_type:"apartment", country:"United Arab Emirates", city:"Dubai", currency:"AED", price:1250000, bedrooms:2, bathrooms:2, area_value:118, area_unit:"sqm", images:[] },
  { id:"demo-3", title:"Residential development plot", description:"A plot suitable for a private residence or future development.", listing_type:"sale", property_type:"land", country:"Kenya", city:"Nairobi", currency:"KES", price:8500000, area_value:450, area_unit:"sqm", images:[] },
  { id:"demo-4", title:"Flexible commercial space", description:"Open-plan commercial premises for a growing business.", listing_type:"rent", property_type:"commercial", country:"United Kingdom", city:"Manchester", currency:"GBP", price:1800, price_period:"month", area_value:160, area_unit:"sqm", images:[] }
];
const hasConfig = !!(process.env.NEXT_PUBLIC_SUPABASE_URL && process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY);
let supabase: SupabaseClient | null = null;
if (hasConfig) supabase = createClient(process.env.NEXT_PUBLIC_SUPABASE_URL!, process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!);
const money = (n:number,c:string) => new Intl.NumberFormat(undefined,{style:"currency",currency:c,maximumFractionDigits:0}).format(n);
const fallbackCover = (type:string) => type==="land" ? "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1000&q=85" : type==="commercial" || type==="office" ? "https://images.unsplash.com/photo-1497366754035-f200968a6e72?w=1000&q=85" : type==="apartment" ? "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=1000&q=85" : "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=1000&q=85";

export default function HomePage() {
  const [listings,setListings] = useState<Listing[]>(demo);
  const [mode,setMode] = useState("all");
  const [query,setQuery] = useState("");
  const [country,setCountry] = useState("");
  const [kind,setKind] = useState("all");
  const [user,setUser] = useState<any>(null);
  const [profile,setProfile] = useState<any>(null);
  const [modal,setModal] = useState<"login"|"create"|"contact"|"dashboard"|null>(null);
  const [selected,setSelected] = useState<Listing|null>(null);
  const [email,setEmail] = useState("");
  const [notice,setNotice] = useState("");
  const [loading,setLoading] = useState(false);
  const [liveReady,setLiveReady] = useState(false);
  const [mobileNav,setMobileNav] = useState(false);
  const [form,setForm] = useState({title:"",description:"",listing_type:"rent",property_type:"house",country:"",city:"",currency:"USD",price:"",price_period:"month",bedrooms:"",bathrooms:"",area_value:"",images:""});
  const [contact,setContact] = useState({name:"",email:"",phone:"",message:"I am interested in this property. Please contact me."});

  useEffect(() => {
    if (!supabase) return;
    supabase.auth.getSession().then(({data})=>setUser(data.session?.user ?? null));
    const {data:listener}=supabase.auth.onAuthStateChange((_event,session)=>setUser(session?.user ?? null));
    return ()=>listener.subscription.unsubscribe();
  },[]);
  useEffect(() => {
    if (!supabase) return;
    let active=true;
    const load=async()=>{
      const {data,error}=await supabase!.from("property_hub_listings").select("*").eq("status","approved").order("featured",{ascending:false}).order("created_at",{ascending:false}).limit(60);
      if(active && !error && data) { setListings(data as Listing[]); setLiveReady(true); }
      if(user){ const {data:p}=await supabase!.from("property_hub_profiles").select("*").eq("id",user.id).maybeSingle(); if(active)setProfile(p); }
    };
    load();
    return ()=>{active=false;};
  },[user]);
  const filtered=useMemo(()=>listings.filter(x=>{
    const text=[x.title,x.city,x.country,x.property_type,x.description].join(" ").toLowerCase();
    return (mode==="all" || x.listing_type===mode) && (!query || text.includes(query.toLowerCase())) && (!country || x.country.toLowerCase().includes(country.toLowerCase())) && (kind==="all" || x.property_type===kind);
  }),[listings,mode,query,country,kind]);
  const update=(key:string,value:string)=>setForm(old=>({...old,[key]:value}));
  const signInWithGoogle=async()=>{if(!supabase){setNotice("Connect the Supabase project to enable accounts.");return;}setLoading(true);const {error}=await supabase.auth.signInWithOAuth({provider:"google",options:{redirectTo:window.location.origin}});if(error){setNotice(error.message);setLoading(false);}};
  const signIn=async(e:React.FormEvent)=>{
    e.preventDefault(); if(!supabase){setNotice("Connect the Supabase project to enable accounts.");return;}
    setLoading(true); const {error}=await supabase.auth.signInWithOtp({email,options:{emailRedirectTo:window.location.origin}});
    setNotice(error?.message ?? "Sign-in link sent. Check your email."); setLoading(false);
  };
  const signOut=async()=>{await supabase?.auth.signOut();setUser(null);setProfile(null);setModal(null);};
  const submitListing=async(e:React.FormEvent)=>{
    e.preventDefault(); if(!user || !supabase){setNotice("Sign in to submit a property.");setModal("login");return;}
    setLoading(true);
    const accountType = profile?.account_type || "landlord";
    await supabase.from("property_hub_profiles").update({account_type:accountType}).eq("id",user.id);
    const payload={owner_id:user.id,title:form.title,description:form.description,listing_type:form.listing_type,property_type:form.property_type,country:form.country,city:form.city,currency:form.currency,price:Number(form.price),price_period:form.listing_type==="sale"?"one_time":form.price_period,bedrooms:form.bedrooms?Number(form.bedrooms):null,bathrooms:form.bathrooms?Number(form.bathrooms):null,area_value:form.area_value?Number(form.area_value):null,images:form.images.split(",").map(x=>x.trim()).filter(Boolean),status:"pending"};
    const {error}=await supabase.from("property_hub_listings").insert(payload);
    setNotice(error?.message ?? "Property submitted for review. It will appear publicly after approval.");
    if(!error){setModal(null);setForm({title:"",description:"",listing_type:"rent",property_type:"house",country:"",city:"",currency:"USD",price:"",price_period:"month",bedrooms:"",bathrooms:"",area_value:"",images:""});}
    setLoading(false);
  };
  const sendEnquiry=async(e:React.FormEvent)=>{
    e.preventDefault(); if(!selected || !supabase){setNotice("Enquiries are available when the database is connected.");return;}
    setLoading(true); const {error}=await supabase.from("property_hub_enquiries").insert({...contact,listing_id:selected.id,sender_id:user?.id??null});
    setNotice(error?.message ?? "Enquiry sent to the listing owner."); if(!error)setModal(null);setLoading(false);
  };
  const myListings=async()=>{if(!supabase||!user)return [];const {data}=await supabase.from("property_hub_listings").select("*").eq("owner_id",user.id).order("created_at",{ascending:false});return data??[];};
  const [owned,setOwned]=useState<Listing[]>([]);
  const [queue,setQueue]=useState<Listing[]>([]);
  const openDashboard=async()=>{if(!user){setModal("login");return;} if(supabase){const mine=await myListings();setOwned(mine as Listing[]);if(profile?.role==="admin"||profile?.role==="moderator"){const {data}=await supabase.from("property_hub_listings").select("*").eq("status","pending").order("created_at");setQueue((data??[]) as Listing[]);}}setModal("dashboard");};
  const moderate=async(id:string,status:"approved"|"rejected")=>{if(!supabase)return;const {error}=await supabase.from("property_hub_listings").update({status}).eq("id",id);if(!error){setQueue(q=>q.filter(x=>x.id!==id));setNotice("Listing "+status+".");}};
  const formatPrice=(x:Listing)=>money(Number(x.price),x.currency)+(x.listing_type==="rent"||x.listing_type==="lease"?" / "+(x.price_period||"month"):"");

  return <main>
    <header className="topbar"><a className="brand" href="#"><span className="brand-mark"><Building2 size={21}/></span><span>BINBAWY <b>PROPERTY HUB</b></span></a><nav className={mobileNav?"nav open":"nav"}><a href="#discover" onClick={()=>setMobileNav(false)}>Discover</a><a href="#how" onClick={()=>setMobileNav(false)}>How it works</a><a href="#agents" onClick={()=>setMobileNav(false)}>For agents</a></nav><div className="top-actions"><button className="text-btn hide-mobile" onClick={openDashboard}>{user?"Dashboard":"Sign in"}</button><button className="primary small" onClick={()=>setModal("create")}><Plus size={16}/> List a property</button><button className="icon-btn mobile-menu" onClick={()=>setMobileNav(!mobileNav)} aria-label="Toggle menu">{mobileNav?<X/>:<Menu/>}</button></div></header>
    <section className="hero"><div className="hero-bg"></div><div className="hero-content"><div className="eyebrow"><Globe2 size={15}/> PROPERTY WITHOUT BORDERS</div><h1>Find a place<br/><em>to call yours.</em></h1><p>Explore homes, apartments, land and commercial spaces across the world. Connect directly with owners and trusted property professionals.</p><div className="search-panel"><div className="search-tabs">{[["all","All properties"],["rent","For rent"],["sale","For sale"],["lease","Land lease"]].map(([v,l])=><button key={v} className={mode===v?"active":""} onClick={()=>setMode(v)}>{l}</button>)}</div><div className="search-fields"><label className="search-main"><Search size={19}/><input value={query} onChange={e=>setQuery(e.target.value)} placeholder="City, country, neighbourhood or keyword"/></label><label className="filter-field"><span>Property type</span><select value={kind} onChange={e=>setKind(e.target.value)}><option value="all">Any type</option><option value="house">House</option><option value="apartment">Apartment</option><option value="land">Land</option><option value="commercial">Commercial</option><option value="office">Office</option><option value="short_stay">Short stay</option></select></label><label className="filter-field"><span>Country</span><input value={country} onChange={e=>setCountry(e.target.value)} placeholder="Any country"/></label><button className="primary search-btn" onClick={()=>document.getElementById("discover")?.scrollIntoView({behavior:"smooth"})}>Search properties <ArrowRight size={17}/></button></div></div><div className="hero-note"><ShieldCheck size={16}/> Listings are reviewed before appearing in public search.</div></div><div className="hero-side-note">DISCOVER<br/>YOUR NEXT<br/>CHAPTER <span>— 01 / 04</span></div></section>
    <section className="trust-strip"><div><strong>Worldwide</strong><span>Search across countries</span></div><div><strong>Direct contact</strong><span>Connect with listing owners</span></div><div><strong>Reviewed listings</strong><span>Moderation against fraud</span></div><div><strong>One platform</strong><span>Rent, buy or lease</span></div></section>
    <section className="section listings-section" id="discover"><div className="section-head"><div><div className="eyebrow dark">THE PROPERTY COLLECTION</div><h2>Places worth <em>discovering.</em></h2><p>Explore available property from owners, landlords and real estate professionals.</p></div><div className="result-count">{filtered.length} <span>properties</span></div></div><div className="active-filters"><span><SlidersHorizontal size={15}/> Refine results</span>{mode!=="all"&&<button onClick={()=>setMode("all")}>{mode==="rent"?"Rent":mode==="sale"?"Sale":"Lease"} ×</button>}{kind!=="all"&&<button onClick={()=>setKind("all")}>{kind} ×</button>}{country&&<button onClick={()=>setCountry("")}>{country} ×</button>}</div>
      <div className="property-grid">{filtered.map((x,i)=><article className="property-card" key={x.id}><div className="property-image"><img src={x.images?.[0]||fallbackCover(x.property_type)} alt={x.title}/>{x.featured&&<span className="featured-tag">FEATURED</span>}<span className="type-tag">{x.listing_type==="rent"?"FOR RENT":x.listing_type==="lease"?"FOR LEASE":"FOR SALE"}</span><button className="save-btn" aria-label="Save property" onClick={()=>setNotice("Sign in to save properties to your shortlist.")}><Heart size={17}/></button></div><div className="property-info"><div className="location"><MapPin size={14}/>{x.city}, {x.country}</div><h3>{x.title}</h3><div className="price">{formatPrice(x)}</div><div className="property-meta">{x.bedrooms!=null&&<span><BedDouble size={15}/>{x.bedrooms} beds</span>}{x.bathrooms!=null&&<span><Bath size={15}/>{x.bathrooms} baths</span>}{x.area_value!=null&&<span><Maximize2 size={14}/>{x.area_value} {x.area_unit||"sqm"}</span>}</div><button className="card-link" onClick={()=>{setSelected(x);setModal("contact");}}>View property <ArrowRight size={16}/></button></div></article>)}</div>
      {filtered.length===0&&<div className="empty"><Search size={28}/><h3>No matching properties yet</h3><p>Try a different location or clear one of your filters.</p><button className="outline" onClick={()=>{setMode("all");setKind("all");setCountry("");setQuery("");}}>Clear filters</button></div>}
      {!liveReady&&<div className="demo-note">Preview mode: sample cards are illustrative, not live property offers. Live listings, accounts and enquiries activate after the Supabase database schema is applied.</div>}
    </section>
    <section className="split-section" id="agents"><div className="split-image"><img src="https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?w=1400&q=85" alt="Modern property interior"/></div><div className="split-copy"><div className="eyebrow dark">YOUR PROPERTY. YOUR AUDIENCE.</div><h2>Make your next<br/><em>move visible.</em></h2><p>Whether you manage one rental or represent a portfolio, BINBAWY PROPERTY HUB gives you a simple place to publish listings and connect with interested people across borders.</p><ul><li><CheckCircle2/> Create a landlord, agent or agency profile</li><li><CheckCircle2/> Publish rentals, sales and land listings</li><li><CheckCircle2/> Receive direct property enquiries</li><li><CheckCircle2/> Upgrade visibility with featured placement</li></ul><button className="primary" onClick={()=>setModal("create")}>Start listing <ArrowRight size={17}/></button></div></section>
    <section className="how-section section" id="how"><div className="eyebrow dark">A CLEARER WAY TO MOVE</div><h2>From search to <em>settled.</em></h2><div className="steps"><div><span>01</span><h3>Discover</h3><p>Search by location, property type and whether you want to rent, buy or lease.</p></div><div><span>02</span><h3>Connect</h3><p>Contact the landlord, owner or agent directly through the listing.</p></div><div><span>03</span><h3>Make it yours</h3><p>Arrange a viewing, verify the property and agree terms with the owner.</p></div></div></section>
    <section className="cta-band"><div><div className="eyebrow">FOR PROPERTY OWNERS & PROFESSIONALS</div><h2>Have a property<br/>to put on the map?</h2></div><button className="light-btn" onClick={()=>setModal("create")}>Publish a listing <ArrowRight size={17}/></button></section>
    <footer><a className="brand footer-brand" href="#"><span className="brand-mark"><Building2 size={20}/></span><span>BINBAWY <b>PROPERTY HUB</b></span></a><span>© {new Date().getFullYear()} BINBAWY PROPERTY HUB. Built for a world on the move.</span><div><a href="#discover">Explore</a><a href="#agents">List property</a><a href="mailto:support@binbawy.com">Support</a></div></footer>

    {notice&&<div className="toast" role="status">{notice}<button onClick={()=>setNotice("")}><X size={16}/></button></div>}
    {modal&&<div className="modal-backdrop" onMouseDown={e=>{if(e.target===e.currentTarget)setModal(null);}}><div className="modal"><button className="modal-close" onClick={()=>setModal(null)}><X/></button>
      {modal==="login"&&<><div className="eyebrow dark">WELCOME BACK</div><h2>Sign in to your<br/><em>property desk.</em></h2><p>Continue securely with your Google account, or request an email sign-in link.</p><button type="button" className="outline full" onClick={signInWithGoogle} disabled={loading}><Globe2 size={17}/> Continue with Google</button><div className="form-hint">OR USE EMAIL</div><form onSubmit={signIn}><label>Email address<input type="email" required value={email} onChange={e=>setEmail(e.target.value)} placeholder="you@example.com"/></label><button className="primary full" disabled={loading}>{loading?"Sending…":"Send sign-in link"} <ArrowRight size={16}/></button></form>{!hasConfig&&<p className="form-hint">Authentication will activate when Supabase is connected.</p>}</>}
      {modal==="create"&&<><div className="eyebrow dark">PUBLISH YOUR PROPERTY</div><h2>Put your property<br/><em>in the picture.</em></h2><p>Listings are reviewed before they become public.</p><form className="listing-form" onSubmit={submitListing}><div className="form-row"><label>Listing title<input required value={form.title} onChange={e=>update("title",e.target.value)} placeholder="e.g. 3-bedroom family home"/></label><label>Account type<select value={profile?.account_type||"landlord"} onChange={e=>setProfile((p:any)=>({...p,account_type:e.target.value}))}><option value="landlord">Landlord / Owner</option><option value="agent">Property agent</option><option value="agency">Real estate agency</option></select></label></div><label>Description<textarea required rows={3} value={form.description} onChange={e=>update("description",e.target.value)} placeholder="Describe the property and its key features"/></label><div className="form-row three"><label>Listing<select value={form.listing_type} onChange={e=>update("listing_type",e.target.value)}><option value="rent">For rent</option><option value="sale">For sale</option><option value="lease">Land lease</option></select></label><label>Property type<select value={form.property_type} onChange={e=>update("property_type",e.target.value)}><option value="house">House</option><option value="apartment">Apartment</option><option value="land">Land</option><option value="commercial">Commercial</option><option value="office">Office</option><option value="short_stay">Short stay</option></select></label><label>Currency<input required maxLength={3} value={form.currency} onChange={e=>update("currency",e.target.value.toUpperCase())}/></label></div><div className="form-row three"><label>Country<input required value={form.country} onChange={e=>update("country",e.target.value)} placeholder="Country"/></label><label>City<input required value={form.city} onChange={e=>update("city",e.target.value)} placeholder="City"/></label><label>Price<input required type="number" min="0" value={form.price} onChange={e=>update("price",e.target.value)} placeholder="Amount"/></label></div><div className="form-row three"><label>Price period<select value={form.price_period} onChange={e=>update("price_period",e.target.value)}><option value="month">Per month</option><option value="week">Per week</option><option value="night">Per night</option><option value="year">Per year</option><option value="one_time">One-time</option></select></label><label>Bedrooms<input type="number" min="0" value={form.bedrooms} onChange={e=>update("bedrooms",e.target.value)}/></label><label>Bathrooms<input type="number" min="0" value={form.bathrooms} onChange={e=>update("bathrooms",e.target.value)}/></label></div><label>Area (sqm / sqft)<input type="number" min="0" value={form.area_value} onChange={e=>update("area_value",e.target.value)} placeholder="Optional"/></label><label>Photo URLs <small>(comma-separated image links for MVP)</small><input value={form.images} onChange={e=>update("images",e.target.value)} placeholder="https://… , https://…"/></label><button className="primary full" disabled={loading}>{loading?"Submitting…":"Submit for review"} <ArrowRight size={16}/></button></form></>}
      {modal==="contact"&&selected&&<><div className="eyebrow dark">PROPERTY ENQUIRY</div><h2>{selected.title}</h2><p className="modal-location"><MapPin size={15}/>{selected.city}, {selected.country} · {formatPrice(selected)}</p><form onSubmit={sendEnquiry}><label>Your name<input required value={contact.name} onChange={e=>setContact({...contact,name:e.target.value})}/></label><label>Email<input required type="email" value={contact.email} onChange={e=>setContact({...contact,email:e.target.value})}/></label><label>Phone <small>(optional)</small><input value={contact.phone} onChange={e=>setContact({...contact,phone:e.target.value})}/></label><label>Message<textarea rows={3} required value={contact.message} onChange={e=>setContact({...contact,message:e.target.value})}/></label><button className="primary full" disabled={loading}>Send enquiry <ArrowRight size={16}/></button></form><p className="form-hint">Always verify ownership and inspect a property before sending money.</p></>}
      {modal==="dashboard"&&<><div className="eyebrow dark">YOUR PROPERTY DESK</div><h2>Manage your<br/><em>listings.</em></h2><p>{user?.email}</p><div className="dashboard-list"><h3>Your submissions</h3>{owned.length?owned.map(x=><div className="dashboard-item" key={x.id}><div><b>{x.title}</b><small>{x.city}, {x.country}</small></div><span className={"status "+(x.status||"pending")}>{x.status}</span></div>):<p>No property submissions yet.</p>}{(profile?.role==="admin"||profile?.role==="moderator")&&<><h3>Review queue ({queue.length})</h3>{queue.map(x=><div className="dashboard-item" key={x.id}><div><b>{x.title}</b><small>{x.city}, {x.country}</small></div><div className="review-actions"><button onClick={()=>moderate(x.id,"approved")}>Approve</button><button onClick={()=>moderate(x.id,"rejected")}>Reject</button></div></div>)}</>}</div><button className="outline full" onClick={signOut}><LogOut size={16}/> Sign out</button></>}
    </div></div>}
  </main>;
}