#!/usr/bin/env python3
"""
Agent Crew Sim — offline multi-agent orchestration demo.
Original implementation. Inspired by (not copied from) CrewAI + AutoGen:
the *role + handoff + critique loop* pattern, reimplemented with pure functions.

Theme variant: Red-Team vs Blue-Team. Builder proposes, Red attacks, Blue hardens.
"""
import argparse, re

def builder(task):
    return (f"PROPOSAL for '{task}': Use a standard email+password login with a "
            f"hashed password stored in the database. Add a 'remember me' checkbox.")

def red_team(proposal):
    weak = []
    if "password" in proposal.lower() and "mfa" not in proposal.lower():
        weak.append("no MFA — brute-force/phishing risk")
    if "remember me" in proposal.lower():
        weak.append("'remember me' extends session lifetime — token-theft risk")
    if "hashed" not in proposal.lower():
        weak.append("passwords not hashed")
    critique = "; ".join(weak) if weak else "no major flaws found"
    return f"RED-TEAM CRITIQUE: {critique}"

def blue_team(proposal, critique):
    hardened = proposal
    if "no MFA" in critique:
        hardened += " Enforce MFA (TOTP or WebAuthn)."
    if "token-theft" in critique:
        hardened = hardened.replace(" Add a 'remember me' checkbox.", "")
        hardened += " Use short-lived rotating tokens instead of 'remember me'."
    if "hashed" in proposal.lower() and "bcrypt" not in proposal.lower():
        hardened = hardened.replace("hashed password", "bcrypt-hashed password (cost=12)")
    return f"HARDENED: {hardened}"

def score(a, b):
    """0..1 quality gain from proposal -> hardened (token overlap proxy)."""
    sa, sb = set(a.lower().split()), set(b.lower().split())
    if not sb:
        return 0.0
    return round(len(sa & sb) / len(sb), 3)

def main():
    ap = argparse.ArgumentParser(description="Agent Crew Sim (offline)")
    ap.add_argument("--task", required=True)
    args = ap.parse_args()

    prop = builder(args.task)
    crit = red_team(prop)
    hard = blue_team(prop, crit)
    s = score(prop, hard)

    print("=" * 64)
    print("AGENT CREW SIM  (Builder -> RedTeam -> BlueTeam)")
    print("=" * 64)
    print(f"[BUILDER]\n  {prop}\n")
    print(f"[RED TEAM]\n  {crit}\n")
    print(f"[BLUE TEAM]\n  {hard}\n")
    print(f"CONSENSUS QUALITY SCORE (proposal->hardened): {s:.2f}")
    print("=" * 64)

if __name__ == "__main__":
    main()
