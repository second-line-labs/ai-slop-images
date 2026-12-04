import { Sparkles, Zap, Lock } from "lucide-react";

// Fixture: first-wave defaults written with Tailwind classes, dark variant.
export default function Landing() {
  return (
    <main className="bg-slate-950 text-white font-sans">
      <section className="relative text-center bg-gradient-to-r from-purple-600 to-blue-600 p-6">
        <div className="absolute w-96 h-96 rounded-full bg-purple-500 blur-3xl opacity-40" />
        <nav className="backdrop-blur-md bg-white/10 rounded-2xl p-6">Flowly</nav>
        <h1 className="text-6xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-pink-400 to-sky-400">
          Scale without limits
        </h1>
        <p className="uppercase tracking-widest text-[10px]">Trusted by 10,000+ teams</p>
        <button className="bg-indigo-500 rounded-2xl shadow-lg shadow-indigo-500/50 p-6">Get Started →</button>
      </section>
      <section className="grid grid-cols-3 gap-6 p-6 text-center">
        <div className="bg-white rounded-2xl shadow-lg p-6 border-l-4 border-indigo-500"><Sparkles /> Fast</div>
        <div className="bg-white rounded-2xl shadow-lg p-6 border-l-4 border-indigo-500"><Zap /> Simple</div>
        <div className="bg-white rounded-2xl shadow-lg p-6 border-l-4 border-indigo-500"><Lock /> Secure</div>
      </section>
    </main>
  );
}
