import { useMemo, useState, useEffect } from 'react'
import './App.css'
import { worldCup2026Matches } from './data/wc2026Matches'
import { worldCup2026Groups } from './data/wc2026Groups'

const bracketStages = [
  'Best third-place Playoff',
  'Round of 32',
  'Round of 16',
  'Quarterfinal',
  'Semifinal',
  'Final',
]

function calculateGroupStandings(matches) {
  const standings = {}
  
  worldCup2026Groups.forEach((group) => {
    standings[group.group] = group.teams.map((team) => ({
      team: team.team,
      played: 0,
      win: 0,
      draw: 0,
      loss: 0,
      points: 0,
    }))
  })

  matches
    .filter((match) => match.stage === 'Group Stage' && match.homeScore !== undefined && match.awayScore !== undefined)
    .forEach((match) => {
      if (!match.group) return
      
      const groupTeams = standings[match.group]
      const homeTeam = groupTeams.find((t) => t.team === match.homeTeam)
      const awayTeam = groupTeams.find((t) => t.team === match.awayTeam)
      
      if (!homeTeam || !awayTeam) return
      
      homeTeam.played += 1
      awayTeam.played += 1
      
      if (match.homeScore > match.awayScore) {
        homeTeam.win += 1
        homeTeam.points += 3
        awayTeam.loss += 1
      } else if (match.homeScore < match.awayScore) {
        awayTeam.win += 1
        awayTeam.points += 3
        homeTeam.loss += 1
      } else {
        homeTeam.draw += 1
        homeTeam.points += 1
        awayTeam.draw += 1
        awayTeam.points += 1
      }
    })

  return standings
}

function formatDate(dateString) {
  const [year, month, day] = dateString.split('-').map(Number)
  const date = new Date(Date.UTC(year, month - 1, day, 0, 0))
  return new Intl.DateTimeFormat('en-US', {
    weekday: 'short',
    month: 'short',
    day: 'numeric',
    timeZone: 'Asia/Kathmandu',
  }).format(date)
}

function parseNepalDateTime(dateString, timeString) {
  const [year, month, day] = dateString.split('-').map(Number)
  const [hour, minute] = timeString.split(':').map(Number)
  const nepalMillis = Date.UTC(year, month - 1, day, hour, minute) - (5 * 60 + 45) * 60 * 1000
  return new Date(nepalMillis)
}

function formatBracketTeamName(teamName, stage) {
  if (stage === 'Final' && teamName.startsWith('Winner SF')) {
    return teamName.endsWith('1') ? 'Finalist 1' : 'Finalist 2'
  }

  if (stage === 'Semifinal' && teamName.startsWith('Winner QF')) {
    return teamName.replace('Winner QF', 'Semifinalist')
  }

  if (stage === 'Quarterfinal' && teamName.startsWith('Winner R16')) {
    return teamName.replace('Winner R16', 'Quarterfinalist')
  }

  if (stage === 'Round of 16' && teamName.startsWith('Winner R32')) {
    return teamName.replace('Winner R32', 'Round of 16 team')
  }

  if (stage === 'Round of 32' && teamName.startsWith('Winner Playoff')) {
    return teamName.replace('Winner Playoff', 'Round of 32 qualifier')
  }

  return teamName
}


function App() {
  const [selectedTab, setSelectedTab] = useState('home')
  const [selectedStage, setSelectedStage] = useState('All')
  const [matches, setMatches] = useState(worldCup2026Matches)
  const matchCount = matches.length

  const groupStandings = useMemo(() => calculateGroupStandings(matches), [matches])

  useEffect(() => {
    const interval = setInterval(() => {
      setMatches((prevMatches) => [...prevMatches])
    }, 5000)
    return () => clearInterval(interval)
  }, [])

  const groupStageMatches = useMemo(() => 
    matches.filter((match) => match.stage === 'Group Stage'), [matches]
  )

  const bracketMatches = useMemo(() =>
    matches.filter((match) => bracketStages.includes(match.stage)), [matches]
  )

  const bracketRounds = useMemo(() =>
    bracketStages
      .map((stage) => ({
        stage,
        matches: bracketMatches.filter((match) => match.stage === stage),
      }))
      .filter((round) => round.matches.length > 0),
    [bracketMatches]
  )

  const nextMatches = useMemo(() => {
    const now = new Date()
    return matches
      .filter((match) => parseNepalDateTime(match.date, match.time) >= now)
      .slice(0, 5)
  }, [matches])

  return (
    <div className="app-shell">
      <header className="hero-panel">
        <div>
          <p className="eyebrow">World Cup 2026</p>
          <h1>All matches synced in one calendar</h1>
          <p className="intro">
            Browse the full 2026 FIFA World Cup schedule in Nepal Time (NPT) and download a ready-to-import calendar file.
          </p>
        </div>
        <div className="hero-actions">
          <a className="button primary" href="/worldcup-2026-calendar.ics" download>
            Download ICS calendar
          </a>
          <a className="button secondary" href="/worldcup-2026-calendar.ics">
            Open calendar file
          </a>
        </div>
      </header>

      <section className="tab-navigation">
        <button
          className={selectedTab === 'home' ? 'tab-button active' : 'tab-button'}
          onClick={() => setSelectedTab('home')}
        >
          Home
        </button>
        <button
          className={selectedTab === 'tables' ? 'tab-button active' : 'tab-button'}
          onClick={() => setSelectedTab('tables')}
        >
          Group Tables
        </button>
        <button
          className={selectedTab === 'matches' ? 'tab-button active' : 'tab-button'}
          onClick={() => setSelectedTab('matches')}
        >
          Group Matches
        </button>
        <button
          className={selectedTab === 'bracket' ? 'tab-button active' : 'tab-button'}
          onClick={() => setSelectedTab('bracket')}
        >
          Knockout Tournament
        </button>
      </section>

      {selectedTab === 'home' && (
        <>
          <section className="summary-panel">
            <div>
              <span className="summary-value">{matchCount}</span>
              <p>Matches included</p>
            </div>
            <div>
              <span className="summary-value">16</span>
              <p>Host cities</p>
            </div>
            <div>
              <span className="summary-value">July 19, 2026</span>
              <p>Final day</p>
            </div>
          </section>

          <section className="timeline-grid">
            <div className="timeline-card">
              <h2>Upcoming matches</h2>
              <ul>
                {nextMatches.map((match) => (
                  <li key={match.id}>
                    <strong>Match {match.matchNumber}</strong>
                    <span>{match.date} • {match.time} NPT</span>
                    <p>
                      {match.homeTeam} vs {match.awayTeam}
                    </p>
                  </li>
                ))}
              </ul>
            </div>
            <div className="timeline-card">
              <h2>Calendar sync</h2>
              <p>
                The ICS file includes all {matchCount} World Cup 2026 matches. Import it into Google Calendar, Outlook, or Apple Calendar to keep every game on your schedule.
              </p>
              <a className="button primary" href="/worldcup-2026-calendar.ics" download>
                Sync my calendar
              </a>
            </div>
          </section>
        </>
      )}

      {selectedTab === 'tables' && (
        <section className="table-section">
          <h2>Group standings</h2>
          <p className="auto-update-notice">Updates every 5 seconds</p>
          <div className="groups-grid">
            {Object.keys(groupStandings)
              .sort()
              .map((groupKey) => (
                <div key={groupKey} className="group-table-card">
                  <h3>Group {groupKey}</h3>
                  <table>
                    <thead>
                      <tr>
                        <th>Team</th>
                        <th>P</th>
                        <th>W</th>
                        <th>D</th>
                        <th>L</th>
                        <th>Pts</th>
                      </tr>
                    </thead>
                    <tbody>
                      {groupStandings[groupKey]
                        .sort((a, b) => b.points - a.points || b.win - a.win)
                        .map((team) => (
                          <tr key={team.team}>
                            <td>{team.team}</td>
                            <td>{team.played}</td>
                            <td>{team.win}</td>
                            <td>{team.draw}</td>
                            <td>{team.loss}</td>
                            <td>{team.points}</td>
                          </tr>
                        ))}
                    </tbody>
                  </table>
                </div>
              ))}
          </div>
        </section>
      )}

      {selectedTab === 'matches' && (
        <section className="matches-section">
          <h2>Group stage matches</h2>
          <div className="filter-bar">
            <button
              className={selectedStage === 'Group Stage' ? 'stage-button active' : 'stage-button'}
              onClick={() => setSelectedStage('Group Stage')}
            >
              All Matches
            </button>
          </div>
          <div className="matches-container">
            <div className="matches-sidebar">
              <h3>Upcoming matches</h3>
              <ul className="upcoming-list">
                {nextMatches.map((match) => (
                  <li key={match.id}>
                    <strong>Match {match.matchNumber}</strong>
                    <span>{match.date} • {match.time} NPT</span>
                    <p>
                      {match.homeTeam} vs {match.awayTeam}
                    </p>
                  </li>
                ))}
              </ul>
              <a className="button primary" href="/worldcup-2026-calendar.ics" download>
                Download calendar
              </a>
            </div>
            <div className="matches-grid">
              {groupStageMatches.map((match) => (
                <article key={match.id} className="match-card">
                  <div className="match-header">
                    <div>
                      <span className="stage-pill">{match.stage}</span>
                      <p className="match-number">Match {match.matchNumber}</p>
                    </div>
                    <h3>{match.homeTeam} vs {match.awayTeam}</h3>
                  </div>
                  <div className="match-details">
                    <div>
                      <strong>{formatDate(match.date)}</strong>
                      <p>{match.time} NPT</p>
                    </div>
                    <div>
                      <strong>Venue</strong>
                      <p>{match.location}</p>
                    </div>
                  </div>
                </article>
              ))}
            </div>
          </div>
        </section>
      )}

      {selectedTab === 'bracket' && (
        <section className="bracket-section">
          <h2>Knockout tournament</h2>
          <div className="bracket-container">
            {bracketRounds.map((round) => (
              <div key={round.stage} className="bracket-round">
                <div className="bracket-round-title">
                  <h3>{round.stage}</h3>
                  <span>{round.matches.length} matches</span>
                </div>
                <div className="bracket-round-matches">
                  {round.matches.map((match) => (
                    <article key={match.id} className="bracket-match-card">
                      <div className="bracket-header">
                        <p className="bracket-match-number">Match {match.matchNumber}</p>
                        <span>{formatDate(match.date)} at {match.time} NPT</span>
                      </div>
                      <div className="bracket-matchup">
                        <div className="bracket-team home-team">
                          <span className="team-name">{formatBracketTeamName(match.homeTeam, match.stage)}</span>
                        </div>
                        <div className="bracket-team away-team">
                          <span className="team-name">{formatBracketTeamName(match.awayTeam, match.stage)}</span>
                        </div>
                      </div>
                      <p className="bracket-location">{match.location}</p>
                    </article>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </section>
      )}

      <section className="demo-section">
        <h2>📝 Update match scores (demo)</h2>
        <p className="demo-info">Enter a match number and scores to update standings in real-time</p>
        <div className="demo-form">
          <input
            type="number"
            id="matchNum"
            placeholder="Match number"
            min="1"
            max={matchCount}
          />
          <input
            type="number"
            id="homeScore"
            placeholder="Home score"
            min="0"
          />
          <input
            type="number"
            id="awayScore"
            placeholder="Away score"
            min="0"
          />
          <button
            className="button primary"
            onClick={() => {
              const matchNum = parseInt(document.getElementById('matchNum').value)
              const homeScore = parseInt(document.getElementById('homeScore').value)
              const awayScore = parseInt(document.getElementById('awayScore').value)
              
              if (!matchNum || homeScore === undefined || awayScore === undefined) {
                alert('Please fill all fields')
                return
              }

              const updatedMatches = matches.map((m) =>
                m.matchNumber === matchNum
                  ? { ...m, homeScore, awayScore }
                  : m
              )
              setMatches(updatedMatches)
              
              document.getElementById('matchNum').value = ''
              document.getElementById('homeScore').value = ''
              document.getElementById('awayScore').value = ''
              alert(`Match ${matchNum} updated! Table will refresh automatically.`)
            }}
          >
            Update Match
          </button>
        </div>
      </section>

      <footer className="note-bar">
        <p>
          This calendar is generated in Nepal Time (NPT) and includes every 2026 FIFA World Cup match. Use the download link above to import the schedule directly into your calendar.
        </p>
      </footer>
    </div>
  )
}

export default App
