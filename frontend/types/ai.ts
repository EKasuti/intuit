// POST api/ask (request)
export type AskRequest = {
  prompt: string;
};

// POST api/ask (response)
export type AskResponse = {
  answer: string;
};
