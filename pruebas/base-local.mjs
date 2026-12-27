import{PGlite}from'@electric-sql/pglite';import http from'http';import fs from'fs';
const db=new PGlite();await db.exec(`create role anon nologin;create role authenticated nologin;create schema auth;create schema extensions;grant usage on schema auth,extensions to anon,authenticated;grant usage on schema public to anon,authenticated;
create table auth.users(id uuid primary key default gen_random_uuid(),email text unique,pw text,raw jsonb);
create function auth.uid() returns uuid language sql stable as $$select nullif(current_setting('request.uid',true),'')::uuid$$;
create function extensions.gen_random_bytes(n int) returns bytea language sql volatile as $$select substr(decode(replace(gen_random_uuid()::text||gen_random_uuid()::text,'-',''),'hex'),1,n)$$;
create role service_role nologin bypassrls;grant usage on schema public to service_role;
create schema net;create table net.pedidos(url text,headers jsonb);create function net.http_post(url text,body jsonb,headers jsonb,timeout_milliseconds int) returns bigint language sql as $$insert into net.pedidos values(url,headers);select 1::bigint$$;
create schema cron;create table cron.job(n text,c text,q text);create table cron.job_run_details(end_time timestamptz);create function cron.schedule(a text,b text,c text) returns bigint language sql as $$insert into cron.job values(a,b,c);select 1::bigint$$;`);
/* pg_net y pg_cron no existen acá: van imitados arriba */
for(const f of fs.readdirSync('../supabase/migrations').sort())await db.exec(fs.readFileSync('../supabase/migrations/'+f,'utf8').replace(/^create extension.*$/gm,''));console.log('migraciones ok');
let cola=Promise.resolve();
http.createServer((q,r)=>{r.setHeader('access-control-allow-origin','*');r.setHeader('access-control-allow-headers','*');if(q.method==='OPTIONS')return r.end();let b='';q.on('data',c=>b+=c).on('end',()=>cola=cola.then(async()=>{const d=JSON.parse(b);try{
 if(d.op==='up'){const x=await db.query('insert into auth.users(email,pw,raw) values($1,$2,$3) returning id,email,raw',[d.email,d.pw,d.raw]);return r.end(JSON.stringify({data:x.rows[0]}))}
 if(d.op==='in'){const x=await db.query('select id,email,raw from auth.users where email=$1 and pw=$2',[d.email,d.pw]);if(!x.rows[0])throw Error('Invalid login credentials');return r.end(JSON.stringify({data:x.rows[0]}))}
 if(d.op==='raiz'){const x=await db.query(d.sql,d.params||[]);return r.end(JSON.stringify({data:x.rows}))}
 const x=await db.transaction(async t=>{await t.query("select set_config('request.uid',$1,true)",[d.uid||'']);await t.exec(`set local role ${d.uid?'authenticated':'anon'}`);return t.query(d.sql,d.params)});r.end(JSON.stringify({data:x.rows}))}catch(e){r.end(JSON.stringify({error:{message:e.message}}))}}))}).listen(8124);
