/**
 * Chat Panel.
 *
 * Allows the user to ask questions about
 * the generated course.
 */

import { useState } from "react";

import {
    Box,
    Button,
    CircularProgress,
    Paper,
    TextField,
    Typography,
} from "@mui/material";

import ReactMarkdown from "react-markdown";

import { sendChat } from "../../api/courseApi";

export default function ChatPanel({
    courseId,
}) {

    const [question, setQuestion] = useState("");
    const [answer, setAnswer] = useState("");
    const [loading, setLoading] = useState(false);

    async function handleAsk() {

        if (!question.trim()) {
            return;
        }

        try {
            setLoading(true);

            const response = await sendChat(
                courseId,
                question,
            );

            setAnswer(
                response.data.data.answer
            );
        }

        finally {
            setLoading(false);
        }
    }

    return (

        <Paper
            sx={{
                mt:5,
                p:3,
            }}
        >

            <Typography
                variant="h6"
                gutterBottom
            >
                AI Assistant
            </Typography>

            <Typography
                color="text.secondary"
                sx={{mb:2}}
            >
                Ask questions about the generated course.
            </Typography>

            <TextField
                fullWidth
                multiline
                minRows={3}
                label="Question"
                value={question}
                onChange={(e)=>
                    setQuestion(
                        e.target.value
                    )
                }
            />

            <Button
                sx={{mt:2}}
                variant="contained"
                onClick={handleAsk}
                disabled={loading}
            >

                {
                    loading
                    ? <CircularProgress
                        size={20}
                        color="inherit"
                    />
                    : "Ask"
                }
            </Button>

            {
                answer && (
                    <Box sx={{mt:4}}>
                        <Typography
                            variant="h6"
                            gutterBottom
                        >
                            Answer
                        </Typography>

                        <ReactMarkdown>
                            {answer}
                        </ReactMarkdown>
                    </Box>
                )
            }
        </Paper>
    );
}