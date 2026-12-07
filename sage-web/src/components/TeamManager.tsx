"use client";

import { useState, useEffect, useCallback } from "react";
import { Users, Shield, UserCog, Lock, AlertTriangle, RefreshCw, CheckCircle2 } from "lucide-react";
import axios from "axios";

interface TeamUser {
  id: string;
  email: string;
  role: string;
  created_at?: string;
}

export function TeamManager() {
  const [users, setUsers] = useState<TeamUser[]>([]);
  const [loading, setLoading] = useState(true);
  const [plan, setPlan] = useState<string | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [statusMsg, setStatusMsg] = useState<string | null>(null);
  const [updatingUserId, setUpdatingUserId] = useState<string | null>(null);

  const fetchUsers = useCallback(() => {
    setLoading(true);
    setErrorMsg(null);
    axios
      .get("/api/org?action=users")
      .then((r) => setUsers(Array.isArray(r.data) ? r.data : []))
      .catch((err: unknown) => {
        const msg = axios.isAxiosError(err)
          ? err.response?.data?.error || err.response?.data?.detail || "Failed to load team members"
          : "Failed to load team members";
        setErrorMsg(String(msg));
        setUsers([]);
      })
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    axios
      .get("/api/org?action=plan")
      .then((r) => {
        const p = r.data?.plan || "free";
        setPlan(p);
        if (p !== "free") fetchUsers();
        else setLoading(false);
      })
      .catch(() => {
        setPlan("free");
        setLoading(false);
      });
  }, [fetchUsers]);

  const updateRole = async (userId: string, newRole: string) => {
    setUpdatingUserId(userId);
    setErrorMsg(null);
    setStatusMsg(null);
    try {
      await axios.patch("/api/org", { user_id: userId, role: newRole });
      setStatusMsg(`Updated member role to '${newRole}'.`);
      fetchUsers();
    } catch (err: unknown) {
      const msg = axios.isAxiosError(err)
        ? err.response?.data?.error || err.response?.data?.detail || "Failed to update member role"
        : "Failed to update member role";
      setErrorMsg(String(msg));
    } finally {
      setUpdatingUserId(null);
    }
  };

  // Upgrade wall for free users
  if (plan === "free") {
    return (
      <div className="flex flex-col items-center justify-center py-16 text-center space-y-4">
        <div className="w-16 h-16 rounded-full bg-zinc-800 border border-zinc-700 flex items-center justify-center">
          <Lock className="w-8 h-8 text-zinc-500" />
        </div>
        <h3 className="text-xl font-black text-white">Team Management is a Pro Feature</h3>
        <p className="text-sm text-zinc-400 max-w-md">
          Invite team members, assign roles, and collaborate on security scans — available on the Pro and Enterprise plans.
        </p>
        <a
          href="/pricing"
          className="inline-block px-6 py-3 bg-gradient-to-r from-emerald-600 to-emerald-500 hover:from-emerald-500 hover:to-emerald-400 rounded-lg font-bold text-white transition-all"
        >
          Upgrade Now →
        </a>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <h3 className="text-sm font-bold text-zinc-400 flex items-center gap-2">
          <Users className="w-4 h-4 text-emerald-400" /> Team Members
        </h3>
        <button
          type="button"
          onClick={fetchUsers}
          disabled={loading}
          aria-label="Refresh team members"
          className="text-zinc-500 hover:text-emerald-400 transition-colors disabled:opacity-50"
        >
          <RefreshCw className={`w-4 h-4 ${loading ? "animate-spin" : ""}`} />
        </button>
      </div>
      {statusMsg && (
        <div
          role="status"
          className="bg-emerald-950/30 border border-emerald-700/50 rounded-lg px-4 py-3 text-xs font-mono text-emerald-300 flex items-center gap-2"
        >
          <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
          <span>{statusMsg}</span>
        </div>
      )}
      {errorMsg && (
        <div
          role="alert"
          className="bg-red-950/40 border border-red-700/50 rounded-lg px-4 py-3 text-xs font-mono text-red-300 flex items-center gap-2"
        >
          <AlertTriangle className="w-4 h-4 text-red-400 shrink-0" />
          <span>{errorMsg}</span>
        </div>
      )}
      {loading ? (
        <p className="text-zinc-500 font-mono text-sm animate-pulse">Loading team...</p>
      ) : users.length === 0 ? (
        <p className="text-zinc-600 font-mono text-sm">No team members found.</p>
      ) : (
        <div className="space-y-2">
          {users.map((u) => (
            <div
              key={u.id}
              className="flex items-center justify-between bg-zinc-900/40 border border-zinc-800 rounded-lg px-4 py-3"
            >
              <div className="flex items-center gap-3">
                <div className="w-8 h-8 rounded-full bg-emerald-900/40 flex items-center justify-center">
                  {u.role === "admin" ? (
                    <Shield className="w-4 h-4 text-amber-400" />
                  ) : (
                    <UserCog className="w-4 h-4 text-zinc-400" />
                  )}
                </div>
                <div>
                  <p className="text-sm text-white font-mono">{u.email}</p>
                  <p className="text-[10px] text-zinc-500">
                    Joined {u.created_at ? new Date(u.created_at).toLocaleDateString() : "—"}
                  </p>
                </div>
              </div>
              <select
                aria-label={`Role for ${u.email}`}
                value={u.role}
                disabled={updatingUserId === u.id}
                onChange={(e) => updateRole(u.id, e.target.value)}
                className="bg-black/50 border border-zinc-700 rounded px-2 py-1 text-xs text-white font-mono focus:outline-none focus:border-emerald-500 disabled:opacity-50"
              >
                <option value="admin">Admin</option>
                <option value="lead">Lead</option>
                <option value="reviewer">Reviewer</option>
                <option value="member">Member</option>
              </select>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
