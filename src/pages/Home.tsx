import { useState } from "react";
import { ButtonPrimary } from "../components/ButtonPrimary";
import { ButtonSecondary } from "../components/ButtonSecondary";
import { Input } from "../components/Input";
import "./Home.css";

interface HomeProps {
  accountId: string;
  onLogout: () => void;
  onAddViewingHistory: () => void;
}

const viewingHistory = [
  {
    id: 1,
    animeTitle: "Example Anime",
    episode: "1",
    watchedDate: "2026-08-13",
    duration: "24 mins",
  },
];

export const Home = ({
  accountId,
  onLogout,
  onAddViewingHistory,
}: HomeProps) => {
  const [search, setSearch] = useState("");
  const normalizedSearch = search.trim().toLocaleLowerCase();
  const filteredHistory = viewingHistory.filter((history) =>
    history.animeTitle.toLocaleLowerCase().includes(normalizedSearch),
  );

  return (
    <main className="home">
      <div className="home__content">
        <div className="home__top-content">
          <header className="home__header">
            <h1 className="home__greeting">
              Hello,
              <br />
              <span>{accountId}</span>
            </h1>

            <div className="home__header-actions">
              <div className="home__search">
                <span className="home__search-icon" aria-hidden="true" />
                <label className="home__visually-hidden" htmlFor="history-search">
                  Search
                </label>
                <Input
                  id="history-search"
                  name="search"
                  type="search"
                  value={search}
                  onChange={(event) => setSearch(event.target.value)}
                  placeholder="search..."
                  className="home__search-input"
                />
              </div>
              <ButtonSecondary
                className="home__logout-button"
                label="Log out"
                onClick={onLogout}
              />
            </div>
          </header>

          <section className="home__history" aria-labelledby="viewing-history-title">
            <h2 id="viewing-history-title" className="home__section-title">
              Viewing history
            </h2>

            <div className="home__table-wrapper">
              <table className="home__table">
                <thead>
                  <tr>
                    <th scope="col">Anime Title</th>
                    <th scope="col">Episode</th>
                    <th scope="col">Watched Date</th>
                    <th scope="col">Duration</th>
                    <th scope="col">Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {filteredHistory.map((history) => (
                    <tr key={history.id}>
                      <td>{history.animeTitle}</td>
                      <td>{history.episode}</td>
                      <td>{history.watchedDate}</td>
                      <td>{history.duration}</td>
                      <td>Edit / Delete</td>
                    </tr>
                  ))}
                  {filteredHistory.length === 0 && (
                    <tr>
                      <td className="home__empty" colSpan={5}>
                        No viewing history found.
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </section>
        </div>

        <footer className="home__footer">
          <p className="home__summary">This week: 24 mins</p>
          <ButtonPrimary
            className="home__add-button"
            label="Add viewing history"
            onClick={onAddViewingHistory}
          />
        </footer>
      </div>
    </main>
  );
};
