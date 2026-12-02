"use client";

import { useState, useEffect, useCallback } from "react";
import {
  Users,
  UserPlus,
  RefreshCw,
  Loader2,
  ShieldAlert,
  CheckCircle2,
  XCircle,
  Trash2,
  Search,
} from "lucide-react";
import axios from "axios";

interface ScimUserResource {
  id: string;
  externalId?: string | null;
  userName: string;
  displayName?: string | null;
  active: boolean;
  role: string;
  meta?: {
    created?: string | null;
    lastModified?: string | null;
  };
}

export function ScimDirectoryPanel() {
  const [users, setUsers] = useState<ScimUserResource[]>([]);
  const [totalResults, setTotalResults] = useState(0);
  const [loading, setLoading] = useState(true);
  const [searchEmail, setSearchEmail] = useState("");
  const [forbiddenMsg, setForbiddenMsg] = useState<string | null>(null);
  const [statusMsg, setStatusMsg] = useState<{ type: "success" | "error"; text: string } | null>(null);

  // Provision form
  const [newEmail, setNewEmail] = useState("");
  const [newDisplayName, setNewDisplayName] = useState("");
  const [newRole, setNewRole] = useState<"member" | "viewer" | "admin">("member");
  const [provisioning, setProvisioning] = useState(false);
  const [busyUserId, setBusyUserId] = useState<string | null>(null);

  const loadUsers = useCallback(async (emailFilter: string) => {
    setLoading(true);
    setForbiddenMsg(null);
    try {
      const qs = emailFilter.trim()
        ? `?filter=${encodeURIComponent(`userName eq "${emailFilter.trim()}"`)}`
        : "";
      const { data } = await axios.get(`/api/scim/v2/Users${qs}`);
      const list = Array.isArray(data?.Resources) ? data.Resources : [];
      setUsers(list);
      setTotalResults(typeof data?.totalResults === "number" ? data.totalResults : list.length);
    } catch (err: unknown) {
      if (axios.isAxiosError(err) && err.response?.status === 403) {
        setForbiddenMsg("Organization admin role required to manage SCIM v2.0 identities.");
      } else {
        setForbiddenMsg(null);
      }
      setUsers([]);
      setTotalResults(0);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadUsers("");
  }, [loadUsers]);

  const handleProvision = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newEmail.trim()) return;
    setProvisioning(true);
    setStatusMsg(null);
    try {
      await axios.post("/api/scim/v2/Users", {
        userName: newEmail.trim(),
        displayName: newDisplayName.trim() || newEmail.trim(),
        role: newRole,
        active: true,
      });
      setStatusMsg({ type: "success", text: `Provisioned ${newEmail.trim()} via SCIM v2.0.` });
      setNewEmail("");
      setNewDisplayName("");
      await loadUsers(searchEmail);
    } catch (err: unknown) {
      if (axios.isAxiosError(err)) {
        setStatusMsg({
          type: "error",
          text: err.response?.data?.detail || err.response?.data?.error || "SCIM provision failed.",
        });
      } else {
        setStatusMsg({ type: "error", text: "SCIM provisioning failed." });
      }
    } finally {
      setProvisioning(false);
    }
  };

  const handleToggleActive = async (user: ScimUserResource) => {
    setBusyUserId(user.id);
    setStatusMsg(null);
    try {
      await axios.patch(`/api/scim/v2/Users/${encodeURIComponent(user.id)}`, {
        active: !user.active,
      });
      setStatusMsg({
        type: "success",
        text: `${user.userName} ${user.active ? "suspended" : "reactivated"}.`,
      });
      await loadUsers(searchEmail);
    } catch (err: unknown) {
      if (axios.isAxiosError(err)) {
        setStatusMsg({
          type: "error",
          text: err.response?.data?.detail || err.response?.data?.error || "SCIM update failed.",
        });
      }
    } finally {
      setBusyUserId(null);
    }
  };

  const handleDelete = async (user: ScimUserResource) => {
    setBusyUserId(user.id);
    setStatusMsg(null);
    try {
      await axios.delete(`/api/scim/v2/Users/${encodeURIComponent(user.id)}`);
      setStatusMsg({ type: "success", text: `Deprovisioned ${user.userName}.` });
      await loadUsers(searchEmail);
    } catch (err: unknown) {
      if (axios.isAxiosError(err)) {
        setStatusMsg({
          type: "error",
          text: err.response?.data?.detail || err.response?.data?.error || "Deprovision failed.",
        });
      }
    } finally {
      setBusyUserId(null);
    }
  };

  return (
    <div className="bg-zinc-900/60 border border-zinc-800 rounded-xl p-6 space-y-5">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div>
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <Users className="w-5 h-5 text-emerald-400" />
            SCIM v2.0 Enterprise Directory Sync
          </h3>
          <p className="text-xs text-zinc-400 mt-1">
            RFC 7643 / 7644 automated identity provisioning, active state toggling, and deprovisioning.
          </p>
        </div>

        <div className="flex items-center gap-2">
          <span className="px-2.5 py-1 rounded bg-black/50 border border-zinc-800 text-[11px] font-mono text-zinc-400">
            Endpoint: /api/scim/v2/Users · {totalResults} synced
          </span>
          <button
            type="button"
            onClick={() => loadUsers(searchEmail)}
            disabled={loading}
            className="p-2 rounded-lg border border-zinc-700 hover:bg-zinc-800 text-zinc-300 disabled:opacity-50"
            title="Refresh SCIM directory"
          >
            <RefreshCw className={`w-3.5 h-3.5 ${loading ? "animate-spin" : ""}`} />
          </button>
        </div>
      </div>

      {statusMsg && (
        <div
          className={`p-3 rounded-lg border text-xs font-mono ${
            statusMsg.type === "success"
              ? "bg-emerald-950/40 border-emerald-800 text-emerald-300"
              : "bg-red-950/40 border-red-800 text-red-300"
          }`}
        >
          {statusMsg.text}
        </div>
      )}

      {forbiddenMsg ? (
        <div className="p-3 rounded-lg bg-amber-950/30 border border-amber-800/50 text-xs font-mono text-amber-300 flex items-center gap-2">
          <ShieldAlert className="w-4 h-4 shrink-0" />
          <span>{forbiddenMsg}</span>
        </div>
      ) : (
        <>
          {/* Provision New SCIM Identity */}
          <form
            onSubmit={handleProvision}
            className="grid grid-cols-1 sm:grid-cols-4 gap-3 bg-black/40 border border-zinc-800 rounded-xl p-4"
          >
            <input
              type="email"
              value={newEmail}
              onChange={(e) => setNewEmail(e.target.value)}
              placeholder="engineer@company.com"
              required
              className="bg-zinc-950 border border-zinc-700 rounded-lg px-3 py-2 text-xs font-mono text-white focus:outline-none focus:border-emerald-500"
            />
            <input
              type="text"
              value={newDisplayName}
              onChange={(e) => setNewDisplayName(e.target.value)}
              placeholder="Display Name (optional)"
              className="bg-zinc-950 border border-zinc-700 rounded-lg px-3 py-2 text-xs font-mono text-white focus:outline-none focus:border-emerald-500"
            />
            <select
              value={newRole}
              onChange={(e) => setNewRole(e.target.value as "member" | "viewer" | "admin")}
              className="bg-zinc-950 border border-zinc-700 rounded-lg px-3 py-2 text-xs font-mono text-white focus:outline-none focus:border-emerald-500"
            >
              <option value="member">Role: Member</option>
              <option value="viewer">Role: Viewer</option>
              <option value="admin">Role: Admin</option>
            </select>
            <button
              type="submit"
              disabled={provisioning || !newEmail.trim()}
              className="bg-emerald-600 hover:bg-emerald-500 text-white font-bold rounded-lg px-3 py-2 text-xs flex items-center justify-center gap-1.5 disabled:opacity-50"
            >
              {provisioning ? (
                <Loader2 className="w-3.5 h-3.5 animate-spin" />
              ) : (
                <UserPlus className="w-3.5 h-3.5" />
              )}
              Provision SCIM User
            </button>
          </form>

          {/* Filter */}
          <div className="flex items-center gap-2">
            <div className="relative flex-1">
              <Search className="w-3.5 h-3.5 text-zinc-500 absolute left-3 top-2.5" />
              <input
                type="text"
                value={searchEmail}
                onChange={(e) => setSearchEmail(e.target.value)}
                placeholder="Filter by exact userName email..."
                className="w-full bg-black/50 border border-zinc-800 rounded-lg pl-8 pr-3 py-2 text-xs font-mono text-white focus:outline-none focus:border-emerald-500"
              />
            </div>
            <button
              type="button"
              onClick={() => loadUsers(searchEmail)}
              className="px-3 py-2 rounded-lg bg-zinc-800 hover:bg-zinc-700 text-xs font-mono text-zinc-200"
            >
              Query
            </button>
          </div>

          {/* Provisioned Directory List */}
          {loading ? (
            <div className="py-6 text-center text-xs font-mono text-zinc-500">
              Syncing SCIM v2.0 directory...
            </div>
          ) : users.length === 0 ? (
            <div className="py-6 text-center text-xs font-mono text-zinc-500 bg-black/30 border border-zinc-800 rounded-xl">
              No SCIM-provisioned identities found.
            </div>
          ) : (
            <div className="space-y-2 max-h-64 overflow-y-auto">
              {users.map((u) => {
                const isBusy = busyUserId === u.id;
                return (
                  <div
                    key={u.id}
                    className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-black/40 border border-zinc-800 rounded-xl p-3"
                  >
                    <div className="space-y-0.5 min-w-0">
                      <div className="flex items-center gap-2 flex-wrap">
                        <span className="text-xs font-bold text-white font-mono">
                          {u.userName}
                        </span>
                        <span className="px-2 py-0.5 rounded bg-zinc-800 text-zinc-300 text-[10px] font-mono uppercase">
                          {u.role}
                        </span>
                        <span
                          className={`inline-flex items-center gap-1 px-2 py-0.5 rounded text-[10px] font-mono ${
                            u.active
                              ? "bg-emerald-950/60 text-emerald-300 border border-emerald-800/60"
                              : "bg-zinc-800 text-zinc-400 border border-zinc-700"
                          }`}
                        >
                          {u.active ? (
                            <CheckCircle2 className="w-3 h-3" />
                          ) : (
                            <XCircle className="w-3 h-3" />
                          )}
                          {u.active ? "Active" : "Suspended"}
                        </span>
                      </div>
                      <p className="text-[11px] font-mono text-zinc-500 truncate">
                        {u.displayName || u.userName} · externalId: {u.externalId || "n/a"}
                      </p>
                    </div>

                    <div className="flex items-center gap-2 shrink-0">
                      <button
                        type="button"
                        onClick={() => handleToggleActive(u)}
                        disabled={isBusy}
                        className="px-2.5 py-1 rounded-lg border border-zinc-700 hover:bg-zinc-800 text-xs text-zinc-300 disabled:opacity-50"
                      >
                        {u.active ? "Suspend" : "Reactivate"}
                      </button>
                      <button
                        type="button"
                        onClick={() => handleDelete(u)}
                        disabled={isBusy}
                        className="p-1.5 rounded-lg border border-red-900/50 hover:bg-red-950/40 text-red-400 disabled:opacity-50"
                        title="Deprovision user"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </>
      )}
    </div>
  );
}
