import { useState } from "react";
import type { FormEvent } from "react";
import { ButtonPrimary } from "../components/ButtonPrimary";
import { ButtonSecondary } from "../components/ButtonSecondary";
import { Input } from "../components/Input";
import "./AddViewingHistory.css";

interface AddViewingHistoryProps {
  onCancel: () => void;
}

export const AddViewingHistory = ({ onCancel }: AddViewingHistoryProps) => {
  const [animeTitle, setAnimeTitle] = useState("");
  const [episode, setEpisode] = useState("");
  const [watchedDate, setWatchedDate] = useState("");
  const [duration, setDuration] = useState("");
  const [note, setNote] = useState("");
  const [isSaved, setIsSaved] = useState(false);

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();

    console.log({ animeTitle, episode, watchedDate, duration, note });
    setIsSaved(true);
  };

  return (
    <main className="add-viewing-history">
      <form className="add-viewing-history__content" onSubmit={handleSubmit}>
        <div className="add-viewing-history__body">
          <header className="add-viewing-history__header">
            <h1 id="add-viewing-history-title" className="add-viewing-history__title">
              Add Viewing History
            </h1>
            <button
              className="add-viewing-history__home-link"
              type="button"
              onClick={onCancel}
            >
              <span aria-hidden="true">←</span>
              Go back to Home
            </button>
          </header>

          <div className="add-viewing-history__fields">
            <div className="add-viewing-history__field">
              <label htmlFor="anime-title">Anime Title</label>
              <Input
                id="anime-title"
                name="animeTitle"
                value={animeTitle}
                onChange={(event) => setAnimeTitle(event.target.value)}
                placeholder="enter here..."
                className="add-viewing-history__input"
              />
            </div>

            <div className="add-viewing-history__field">
              <label htmlFor="episode">Episode</label>
              <Input
                id="episode"
                name="episode"
                type="number"
                value={episode}
                onChange={(event) => setEpisode(event.target.value)}
                className="add-viewing-history__input"
              />
            </div>

            <div className="add-viewing-history__field">
              <label htmlFor="watched-date">Watched Date</label>
              <Input
                id="watched-date"
                name="watchedDate"
                type="date"
                value={watchedDate}
                onChange={(event) => setWatchedDate(event.target.value)}
                className="add-viewing-history__input"
              />
            </div>

            <div className="add-viewing-history__field">
              <label htmlFor="duration">Duration</label>
              <Input
                id="duration"
                name="duration"
                value={duration}
                onChange={(event) => setDuration(event.target.value)}
                className="add-viewing-history__input"
              />
            </div>

            <div className="add-viewing-history__field">
              <label htmlFor="note">Note</label>
              <Input
                id="note"
                name="note"
                value={note}
                onChange={(event) => setNote(event.target.value)}
                className="add-viewing-history__input add-viewing-history__input--note"
              />
            </div>
          </div>
        </div>

        <footer className="add-viewing-history__footer">
          <p className="add-viewing-history__message" role="status" aria-live="polite">
            {isSaved ? "Viewing history saved successfully." : ""}
          </p>
          <div className="add-viewing-history__actions">
            <ButtonSecondary
              className="add-viewing-history__button"
              label="Cancel"
              type="button"
              onClick={onCancel}
            />
            <ButtonPrimary
              className="add-viewing-history__button"
              label="Save"
              type="submit"
            />
          </div>
        </footer>
      </form>
    </main>
  );
};
