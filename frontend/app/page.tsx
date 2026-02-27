export default function Home() {
  return (
    <div className="min-h-screen">
      {/* Header */}
      <header className="sticky top-0 z-10 bg-white/90 backdrop-blur-md border-b border-[#1D2935]/5">
        <div className="max-w-6xl mx-auto px-6">
          <nav className="flex items-center justify-between py-4">
            <div className="flex items-center gap-3">
              <div className="w-12 h-12 rounded-full bg-gradient-to-br from-[#E8D3B0] to-[#1CCACB] border-2 border-[#1D2935] flex items-center justify-center relative shadow-[0_10px_40px_rgba(29,41,53,0.25)]">
                <div className="absolute top-[12%] left-[11%] w-5 h-5 rounded-full bg-white"></div>
                <div className="absolute bottom-[12%] right-[10%] w-3 h-3 rounded-full bg-[#1D2935]"></div>
              </div>
              <div>
                <p className="font-bold text-[#1D2935]">CookieGPT</p>
                <p className="text-xs text-[#A9B0C4]">Self-hostable Baking AI</p>
              </div>
            </div>
            <div className="flex gap-4 text-sm">
              <a href="#demo" className="px-3 py-2 rounded-full hover:bg-[#1CCACB]/15 transition-colors">Demo</a>
              <a href="#features" className="px-3 py-2 rounded-full hover:bg-[#1CCACB]/15 transition-colors">Features</a>
              <a href="/login" className="px-3 py-2 rounded-full hover:bg-[#1CCACB]/15 transition-colors">Login</a>
            </div>
          </nav>
        </div>
      </header>

      {/* Hero Section */}
      <main className="max-w-6xl mx-auto px-6 py-12">
        <div className="grid gap-8 md:grid-cols-2">
          <div>
            <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-[#1CCACB]/12 border border-[#1CCACB]/40 text-sm font-semibold text-[#0c3f49] mb-6">
              Playful AI baking companion
            </div>
            <h1 className="text-4xl md:text-5xl font-bold font-['Nunito'] mb-4 text-[#1D2935]">
              CookieGPT: Your Self‑Hostable AI for Baking and Research
            </h1>
            <p className="text-lg text-[#2c3a4d] mb-6 leading-relaxed">
              Store your research, generate and save recipes, and get smart suggestions when you're stuck—powered by OpenAI, Anthropic, or Ollama. Cozy, clear, and under your control.
            </p>
            <div className="flex flex-wrap gap-3">
              <button className="px-6 py-4 rounded-full bg-[#1CCACB] text-[#042a2b] font-semibold shadow-[0_15px_30px_rgba(28,202,203,0.35)] hover:transform hover:-translate-y-1 transition-all">
                Get Started Self‑Hosting
              </button>
              <button className="px-6 py-4 rounded-full border border-[#1CCACB] text-[#1D2935] font-semibold hover:transform hover:-translate-y-1 transition-all">
                Try the Demo
              </button>
            </div>
          </div>

          <div className="rounded-[32px] bg-gradient-to-br from-[#1CCACB] to-[#0F8A8A] text-white p-6 min-h-[300px] flex flex-col justify-between shadow-[0_10px_40px_rgba(29,41,53,0.25)] relative overflow-hidden">
            <div className="text-5xl mb-4">🍪👾</div>
            <p className="relative z-10">
              Friendly monster mascot keeping the crumbs tidy while you debug the perfect crust.
            </p>
            <p className="text-sm opacity-90 relative z-10">
              Circular logomark ready for favicons and avatars.
            </p>
            <div className="absolute w-32 h-32 bg-[#F8E4CA]/70 rounded-full -bottom-8 -right-10 blur-sm"></div>
            <div className="absolute inset-3 border-2 border-dashed border-white/40 rounded-[32px] pointer-events-none"></div>
          </div>
        </div>

        {/* Features Preview */}
        <section id="features" className="mt-16">
          <h2 className="text-3xl font-bold font-['Nunito'] mb-6 text-[#1D2935]">
            Features
          </h2>
          <div className="grid gap-6 md:grid-cols-3">
            <div className="bg-white rounded-[28px] p-6 shadow-[0_10px_40px_rgba(29,41,53,0.25)] border border-[#1D2935]/8">
              <h3 className="font-semibold text-lg mb-2">Chat + Thread Management</h3>
              <p className="text-[#3a485d]">
                Pin, archive, and tag conversations. Drag threads to reorder and keep quick access to research.
              </p>
            </div>
            <div className="bg-white rounded-[28px] p-6 shadow-[0_10px_40px_rgba(29,41,53,0.25)] border border-[#1D2935]/8">
              <h3 className="font-semibold text-lg mb-2">Recipe Memory & Library</h3>
              <p className="text-[#3a485d]">
                Save sessions, version tweaks, compare outcomes, mark keepers, and export to Markdown or PDF.
              </p>
            </div>
            <div className="bg-white rounded-[28px] p-6 shadow-[0_10px_40px_rgba(29,41,53,0.25)] border border-[#1D2935]/8">
              <h3 className="font-semibold text-lg mb-2">Model Agnostic</h3>
              <p className="text-[#3a485d]">
                Plug Anthropic, OpenAI, or local Ollama endpoints. Switch models without rewriting chats.
              </p>
            </div>
          </div>
        </section>
      </main>

      {/* Floating Action Button */}
      <button className="fixed right-6 bottom-8 px-6 py-4 rounded-full bg-[#1CCACB] text-[#052b31] font-bold shadow-[0_20px_30px_rgba(28,202,203,0.35)] hover:scale-105 transition-transform">
        Stuck? Suggest Something
      </button>
    </div>
  );
}
