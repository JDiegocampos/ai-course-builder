/**
 * Course Editor.
 *
 * Allows editing the generated structure,
 * generating educational content and publishing
 * the course.
 */

import { useEffect, useState } from "react";
import CourseEditor from "../components/course/CourseEditor";
import ModuleCard from "../components/module/ModuleCard";
import CreateModuleDialog from "../components/module/CreateModuleDialog";
import ChatPanel from "../components/chat/ChatPanel";
import { useParams } from "react-router-dom";
import Loading from "../components/common/Loading";
import Layout from "../components/common/Layout";
import {
    LinearProgress,
} from "@mui/material";

import {
    Box,
    Button,
    Divider,
    Paper,
    Typography,
} from "@mui/material";

import {
    generateContent,
    getCourse,
    getStatus,
    publishCourse,
} from "../api/courseApi";

export default function Editor() {
    const { id } = useParams();
    const [course, setCourse] = useState(null);
    const [loading, setLoading] = useState(true);
    const [generating, setGenerating] = useState(false);
    const [publishing, setPublishing] = useState(false);

    useEffect(() => {
        loadCourse();

    }, []);

    useEffect(() => {

        if (!generating) return;

        const interval = setInterval(async () => {
            const response = await getStatus(id);
            const updated = response.data.data;

            setCourse((previous) => ({
                ...previous,
                ...updated,
            }));

            if (updated.status === "READY") {
                clearInterval(interval);
                loadCourse();
                setGenerating(false);
            }

        }, 3000);

        return () => clearInterval(interval);

    }, [generating, id]);

    async function loadCourse() {
        const response = await getCourse(id);
        setCourse(response.data.data);
        setLoading(false);
    }

    async function handleGenerateContent() {
        await generateContent(id);
        setGenerating(true);
    }

    async function handlePublish() {
        setPublishing(true);
        await publishCourse(id);
        alert("Course published successfully.");
        await loadCourse();
        setPublishing(false);
    }

    if (loading)

        return (

            <Box
                sx={{
                    mt: 10,
                    textAlign: "center",
                }}
            >
                <Loading />
            </Box>
        );

    return (

        <Layout
            maxWidth="lg"
            sx={{
                mt: 5,
                mb: 5,
            }}
        >

            <Paper
                sx={{
                    p: 4,
                }}
            >

                <Typography
                    variant="h4"
                >
                    {course.title}
                </Typography>

                {
                    generating && (
                        <Box sx={{mt:3}}>

                            <Typography>
                                Generating educational content...
                            </Typography>

                            <LinearProgress
                                variant="determinate"
                                value={course.progress ?? 0}
                                sx={{mt:1}}
                            />
                        </Box>
                    )
                }

                <Typography
                    color="text.secondary"
                    sx={{
                        mt: 1,
                    }}
                >
                    {course.description}
                </Typography>

                <Divider
                    sx={{
                        my: 4,
                    }}
                />

                <CourseEditor
                    course={course}
                    onUpdated={setCourse}
                />

                <Typography
                    variant="h6"
                >
                    Modules
                </Typography>

                <CreateModuleDialog
                    courseId={course.id}
                    onCreated={setCourse}
                />

                {
                    course.modules.length === 0 ? (
                        <Typography
                            color="text.secondary"
                            sx={{mt:2}}
                        >
                            No modules created yet.
                        </Typography>
                    ) : (

                        course.modules.map(
                            module => (
                                <ModuleCard
                                    key={module.id}
                                    module={module}
                                    onUpdated={setCourse}
                                />
                            )
                        )
                    )
                }

                <Box
                    sx={{
                        mt: 5,
                        display: "flex",
                        gap: 2,
                    }}
                >

                    <Button
                        variant="contained"

                        onClick={
                            handleGenerateContent
                        }

                        disabled={
                            generating
                        }

                    >

                        {
                            generating
                                ? "Generating..."
                                : "Generate Content"
                        }
                    </Button>

                    <Button
                        variant="outlined"

                        onClick={
                            handlePublish
                        }

                        disabled={
                            publishing ||
                            course.status !== "READY"
                        }

                    >

                        {
                            publishing
                                ? "Publishing..."
                                : "Publish to Moodle"
                        }
                    </Button>
                </Box>

                {
                    course.status === "READY" && (
                        <ChatPanel
                            courseId={course.id}
                        />
                    )
                }
            </Paper>
        </Layout>
    );
}