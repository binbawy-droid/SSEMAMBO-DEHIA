// Private founder-only Gumroad revenue endpoint. Never return buyer PII or license keys.
const SUPABASE_URL = 'https://sfcricqrwzqzcegfktmc.supabase.co';
const SUPABASE_ANON_KEY = 'sb_publishable_xidfw3k2Uo2JiiRwJGAHBw_M_fsGPxt';

function send(res, status, body) {
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'private, no-store, max-age=0');
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Vary', 'Authorization');
  return res.status(status).json(body);
}
function money(value) {
  const n = Number(value);
  return Number.isFinite(n) ? n : 0;
}
module.exports = async function handler(req, res) {
  if (req.method !== 'GET') return send(res, 405, { error: 'Method not allowed.' });
  const auth = req.headers.authorization || '';
  const match = auth.match(/^Bearer\s+(.+)$/i);
  if (!match) return send(res, 401, { error: 'Sign-in required.' });
  try {
    const userResponse = await fetch(SUPABASE_URL + '/auth/v1/user', {
      headers: { apikey: SUPABASE_ANON_KEY, Authorization: 'Bearer ' + match[1] }
    });
    if (!userResponse.ok) return send(res, 401, { error: 'Your sign-in session is invalid or expired.' });
    const user = await userResponse.json();
    const providers = user.app_metadata?.providers || [];
    const isAdmin = String(user.email || '').toLowerCase() === 'binbawy@gmail.com'
      && user.app_metadata?.role === 'admin'
      && (providers.includes('google') || user.app_metadata?.provider === 'google');
    if (!isAdmin) return send(res, 403, { error: 'Founder access required.' });
    const token = process.env.GUMROAD_ACCESS_TOKEN;
    if (!token) return send(res, 503, { error: 'Gumroad is not connected yet. Add GUMROAD_ACCESS_TOKEN to the Vercel project environment.' });

    const range = String(req.query.range || '30');
    const days = range === 'all' ? null : Math.max(1, Math.min(365, Number(range) || 30));
    const after = days ? new Date(Date.now() - days * 86400000).toISOString().slice(0, 10) : null;
    const sales = [];
    let pageKey = null;
    for (let page = 0; page < 20; page++) {
      const url = new URL('https://api.gumroad.com/v2/sales');
      url.searchParams.set('access_token', token);
      if (after) url.searchParams.set('after', after);
      if (pageKey) url.searchParams.set('page_key', pageKey);
      const response = await fetch(url.toString(), { headers: { Accept: 'application/json' } });
      if (!response.ok) {
        if (response.status === 429) return send(res, 503, { error: 'Gumroad rate limit reached. Try again shortly.' });
        return send(res, 502, { error: 'Gumroad could not return sales data. Check the access token and its view_sales scope.' });
      }
      const data = await response.json();
      if (!data.success) return send(res, 502, { error: 'Gumroad reported that the sales request failed.' });
      sales.push(...(Array.isArray(data.sales) ? data.sales : []));
      pageKey = data.next_page_key || null;
      if (!pageKey) break;
    }
    const valid = sales.filter(s => !s.refunded && !s.chargebacked && !s.chargedback);
    const gross = valid.reduce((sum, s) => sum + money(s.price), 0);
    const fees = valid.reduce((sum, s) => sum + money(s.gumroad_fee), 0);
    const byProduct = new Map();
    for (const sale of valid) {
      const name = String(sale.product_name || 'Unnamed product').slice(0, 120);
      const item = byProduct.get(name) || { name, orders: 0, gross: 0 };
      item.orders += 1;
      item.gross += money(sale.price);
      byProduct.set(name, item);
    }
    const recent = [...valid].sort((a,b) => new Date(b.created_at || b.daystamp || 0) - new Date(a.created_at || a.daystamp || 0)).slice(0, 12).map(s => ({
      product: String(s.product_name || 'Unnamed product').slice(0, 120),
      date: s.created_at ? new Date(s.created_at).toISOString().slice(0, 10) : String(s.daystamp || '').slice(0, 30),
      amount: money(s.price),
      status: s.recurring_charge ? 'Subscription' : 'Paid'
    }));
    return send(res, 200, {
      currency: 'USD',
      period_label: days ? 'Last ' + days + ' days' : 'All available history',
      generated_at: new Date().toISOString(),
      totals: { gross: Number(gross.toFixed(2)), fees: Number(fees.toFixed(2)), net: Number((gross - fees).toFixed(2)), orders: valid.length },
      products: [...byProduct.values()].sort((a,b) => b.gross - a.gross).slice(0, 8),
      recent
    });
  } catch (error) {
    return send(res, 500, { error: 'Revenue service error. Try again later.' });
  }
};
