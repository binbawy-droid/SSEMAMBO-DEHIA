export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'Method not allowed' });

  const { clientName, businessName, offerName, value, notes } = req.body || {};
  const apiKey = process.env.OPENAI_API_KEY;
  if (!apiKey) return res.status(500).json({ error: 'Missing OPENAI_API_KEY' });

  try {
    const response = await fetch('https://api.openai.com/v1/chat/completions', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${apiKey}`
      },
      body: JSON.stringify({
        model: 'gpt-4o-mini',
        messages: [
          {
            role: 'system',
            content: 'You are the project scoping assistant for Binbawy Tech (Kampala, Uganda). Write a concise 5-bullet project scope, milestone timeline, and friendly WhatsApp confirmation reply.'
          },
          {
            role: 'user',
            content: `Client: ${clientName} (${businessName})\nPackage: ${offerName} ($${value} USD)\nNotes: ${notes}`
          }
        ]
      })
    });
    const data = await response.json();
    const reply = data.choices?.[0]?.message?.content || 'No response generated.';
    return res.status(200).json({ scope: reply });
  } catch (err) {
    return res.status(500).json({ error: 'Failed to reach OpenAI API' });
  }
}
